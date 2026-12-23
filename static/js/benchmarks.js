const API = "/api"; // adjust to match how your other JS calls the API

async function loadBenchmarkCompare(ids, category = "gaming") {
  const q = ids.map(id => `ids=${encodeURIComponent(id)}`).join("&");
  const cat = category ? `&category=${category}` : "";
  const res = await fetch(`${API}/compare/benchmarks?${q}${cat}`);
  const data = await res.json();
  renderBenchmarkChart(data);
  renderBenchmarkTable(data);
}

function renderBenchmarkChart(data) {
  const canvas = document.getElementById("benchmark-chart");
  if (!canvas) return;

  const labels = data.rows.map(r => r.label);
  const colors = ["#76b900", "#ed1c24", "#0071c5", "#ff9900"];

  const datasets = data.products.map((p, i) => ({
    label: p.name,
    data: data.rows.map(r => r.values[i]?.value ?? null),
    backgroundColor: colors[i % colors.length],
  }));

  if (window._benchChart) window._benchChart.destroy();
  window._benchChart = new Chart(canvas, {
    type: "bar",
    data: { labels, datasets },
    options: {
      responsive: true,
      plugins: { legend: { position: "bottom" } },
      scales: { y: { beginAtZero: true } },
    },
  });
}

function renderBenchmarkTable(data) {
  const el = document.getElementById("benchmark-table");
  if (!el) return;

  const header = `<tr><th>Benchmark</th>${data.products.map(p => `<th>${p.name}</th>`).join("")}</tr>`;
  const body = data.rows.map(r => {
    const cells = r.values.map(v => {
      const best = Math.max(...r.values.map(x => x.value ?? -Infinity));
      const cls = v.value === best && best > -Infinity ? ' class="best"' : "";
      return `<td${cls}>${v.display}</td>`;
    }).join("");
    return `<tr><td>${r.label}</td>${cells}</tr>`;
  }).join("");

  el.innerHTML = `<table>${header}${body}</table>`;
}

// expose for your existing compare UI
window.loadBenchmarkCompare = loadBenchmarkCompare;