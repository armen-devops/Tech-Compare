const BENCH_API = "/api";
let _lastBenchData = null;

const VENDOR_COLORS = { NVIDIA: "#76b900", AMD: "#ed1c24", Intel: "#0071c5" };

function benchColorFor(product, index) {
  if (product?.manufacturer && VENDOR_COLORS[product.manufacturer]) return VENDOR_COLORS[product.manufacturer];
  const fallback = ["#76b900", "#ed1c24", "#0071c5", "#ff9900"];
  return fallback[index % fallback.length];
}

async function fetchBenchmarkCompare(ids, category = "") {
  const q = ids.map(id => `ids=${encodeURIComponent(id)}`).join("&");
  const cat = category ? `&category=${encodeURIComponent(category)}` : "";
  const res = await fetch(`${BENCH_API}/compare/benchmarks?${q}${cat}`);
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }));
    throw new Error(err.detail || "Failed to load benchmarks");
  }
  return res.json();
}

function renderBenchmarkChart(data) {
  const canvas = document.getElementById("benchmark-chart");
  if (!canvas) return;
  if (!data.rows.length) {
    if (window._benchChart) { window._benchChart.destroy(); window._benchChart = null; }
    return;
  }
  const labels = data.rows.map(r => r.label);
  const datasets = data.products.map((p, i) => ({
    label: p.name || p.id,
    data: data.rows.map(r => {
      const v = r.values.find(x => x.product_id === p.id);
      return v?.value ?? null;
    }),
    backgroundColor: benchColorFor(p, i),
    borderColor: benchColorFor(p, i),
    borderWidth: 1,
  }));
  if (window._benchChart) window._benchChart.destroy();
  window._benchChart = new Chart(canvas, {
    type: "bar",
    data: { labels, datasets },
    options: {
      responsive: true, maintainAspectRatio: false,
      plugins: {
        legend: { position: "bottom" },
        tooltip: {
          callbacks: {
            label: (ctx) => `${ctx.dataset.label}: ${ctx.parsed.y ?? "N/A"} ${data.rows[ctx.dataIndex]?.unit || ""}`,
          },
        },
      },
      scales: { y: { beginAtZero: true, title: { display: true, text: data.rows[0]?.unit || "score" } } },
    },
  });
}

function renderBenchmarkTable(data) {
  const el = document.getElementById("benchmark-table");
  if (!el) return;
  if (!data.rows.length) {
    el.innerHTML = `<p class="bench-empty">No benchmark data for the selected products.</p>`;
    return;
  }
  const header = `<thead><tr><th>Benchmark</th>${data.products.map(p => `<th>${p.name || p.id}</th>`).join("")}</tr></thead>`;
  const bodyRows = data.rows.map(row => {
    const numeric = row.values.map(v => (typeof v.value === "number" ? v.value : null));
    const best = Math.max(...numeric.filter(v => v !== null));
    const cells = row.values.map(v => {
      const isBest = typeof v.value === "number" && v.value === best && best > -Infinity;
      return `<td class="${isBest ? "best" : ""}">${v.display}</td>`;
    }).join("");
    return `<tr><td class="bench-label">${row.label}</td>${cells}</tr>`;
  }).join("");
  el.innerHTML = `<table class="bench-table">${header}<tbody>${bodyRows}</tbody></table>`;
}

function renderBenchmarkError(message) {
  const el = document.getElementById("benchmark-table");
  if (el) el.innerHTML = `<p class="bench-error">${message}</p>`;
}

// Filter rows locally by search input
function applyBenchSearch() {
  if (!_lastBenchData) return;
  const q = (document.getElementById("bench-search")?.value || "").trim().toLowerCase();
  if (!q) {
    renderBenchmarkChart(_lastBenchData);
    renderBenchmarkTable(_lastBenchData);
    return;
  }
  const filtered = {
    ..._lastBenchData,
    rows: _lastBenchData.rows.filter(r =>
      r.label.toLowerCase().includes(q) || (r.test || "").toLowerCase().includes(q)
    ),
  };
  renderBenchmarkChart(filtered);
  renderBenchmarkTable(filtered);
}

async function loadBenchmarkCompare(ids, category = "") {
  if (!ids || ids.length < 2) {
    renderBenchmarkError("Select at least two products to see benchmarks.");
    return null;
  }
  try {
    const data = await fetchBenchmarkCompare(ids, category);
    _lastBenchData = data;
    applyBenchSearch();
    return data;
  } catch (err) {
    renderBenchmarkError(err.message);
    console.error(err);
    return null;
  }
}

// Search box listener
document.addEventListener("DOMContentLoaded", () => {
  document.getElementById("bench-search")?.addEventListener("input", applyBenchSearch);
});

window.loadBenchmarkCompare = loadBenchmarkCompare;