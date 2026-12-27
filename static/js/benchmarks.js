// static/js/benchmarks.js
const BENCH_API = "/api";

const VENDOR_COLORS = { NVIDIA: "#76b900", AMD: "#ed1c24", Intel: "#0071c5" };

let _lastBenchIds = [];
let _lastBenchData = null;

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

function filterBenchmarkData(data, query) {
  if (!query || !query.trim()) return data;
  const terms = query.toLowerCase().split(/\s+/).filter(Boolean);
  const rows = data.rows.filter(row => {
    const haystack = `${row.label || ""} ${row.test || ""} ${row.category || ""}`.toLowerCase();
    return terms.every(t => haystack.includes(t));
  });
  return { ...data, rows };
}

function renderBenchmarkChart(data) {
  const canvas = document.getElementById("benchmark-chart");
  if (!canvas) return;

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

  if (!labels.length) {
    window._benchChart = null;
    return;
  }

  window._benchChart = new Chart(canvas, {
    type: "bar",
    data: { labels, datasets },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { position: "bottom" },
        tooltip: {
          callbacks: {
            label: (ctx) =>
              `${ctx.dataset.label}: ${ctx.parsed.y ?? "N/A"} ${data.rows[ctx.dataIndex]?.unit || ""}`,
          },
        },
      },
      scales: {
        y: {
          beginAtZero: true,
          title: { display: true, text: data.rows[0]?.unit || "score" },
        },
      },
    },
  });
}

function renderBenchmarkTable(data) {
  const el = document.getElementById("benchmark-table");
  if (!el) return;

  if (!data.rows.length) {
    el.innerHTML = `<p class="bench-empty">No benchmarks matched your search.</p>`;
    return;
  }

  const header = `
    <thead>
      <tr>
        <th>Benchmark</th>
        ${data.products.map(p => `<th>${p.name || p.id}</th>`).join("")}
      </tr>
    </thead>`;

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

function applyBenchmarkView() {
  if (!_lastBenchData) return;
  const query = document.getElementById("bench-search")?.value || "";
  const filtered = filterBenchmarkData(_lastBenchData, query);
  renderBenchmarkChart(filtered);
  renderBenchmarkTable(filtered);
}

async function loadBenchmarkCompare(ids, category = "") {
  if (!ids || ids.length < 2) {
    renderBenchmarkError("Select at least two products to see benchmarks.");
    return null;
  }
  _lastBenchIds = ids;
  try {
    const data = await fetchBenchmarkCompare(ids, category);
    _lastBenchData = data;
    applyBenchmarkView();
    return data;
  } catch (err) {
    renderBenchmarkError(err.message);
    console.error(err);
    return null;
  }
}

// Live search + category listeners (bound once DOM is ready)
document.addEventListener("DOMContentLoaded", () => {
  const search = document.getElementById("bench-search");
  const select = document.getElementById("bench-category");

  if (search) {
    let timer;
    search.addEventListener("input", () => {
      clearTimeout(timer);
      timer = setTimeout(applyBenchmarkView, 150);
    });
  }

  if (select) {
    select.addEventListener("change", () => {
      const ids = _lastBenchIds.length
        ? _lastBenchIds
        : ["compare-a", "compare-b", "compare-c", "compare-d"]
            .map(id => document.getElementById(id)?.value)
            .filter(Boolean);
      loadBenchmarkCompare(ids, select.value);
    });
  }
});

window.loadBenchmarkCompare = loadBenchmarkCompare;