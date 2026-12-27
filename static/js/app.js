const API = "/api";
let products = [];
const $ = (id) => document.getElementById(id);

async function api(path) {
  const response = await fetch(`${API}${path}`);
  const data = await response.json();
  if (!response.ok) throw new Error(data.detail || "Request failed");
  return data;
}
function toast(message) {
  const el = $("toast"); el.textContent = message; el.classList.add("show");
  setTimeout(() => el.classList.remove("show"), 2300);
}
function showView(name) {
  document.querySelectorAll(".view").forEach(v => v.classList.add("hidden"));
  $(`${name}-view`).classList.remove("hidden");
  document.querySelectorAll(".nav[data-view]").forEach(b => b.classList.toggle("active", b.dataset.view === name));
  $("page-title").textContent = name === "dashboard" ? "Dashboard" : name === "catalog" ? "Hardware catalog" : "Compare hardware";
  if (name === "catalog") loadCatalog();
  if (name === "compare") populateCompareSelectors();
}
function productCard(p) {
  const specs = p.kind === "GPU"
    ? [`${p.vram_gb ?? "—"} GB VRAM`, p.architecture, p.memory_type ?? "Memory N/A"]
    : [`${p.cores ?? "—"} cores`, `${p.threads ?? "—"} threads`, p.socket ?? "Socket N/A"];
  return `<article class="product-card">
    <div class="product-top"><span class="type-tag">${p.kind}</span><span class="brand-tag">${p.manufacturer}</span></div>
    <h4>${escapeHtml(p.name)}</h4><div class="sub">${escapeHtml(p.family)} · ${escapeHtml(p.architecture)}</div>
    <div class="mini-specs">${specs.map(s => `<span>${escapeHtml(String(s))}</span>`).join("")}</div>
    <div class="card-actions"><span class="muted">${p.release_year ?? "Year N/A"}</span><button class="text-btn" data-detail="${p.id}">View specifications ↗</button></div>
  </article>`;
}
function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#039;"}[c]));
}
async function loadOverview() {
  const data = await api("/overview");
  $("total-count").textContent = data.total;
  $("gpu-count").textContent = data.gpus;
  $("cpu-count").textContent = data.cpus;
  $("brand-count").textContent = data.manufacturers.length;
}
async function loadCatalog() {
  const params = new URLSearchParams();
  const q = $("search-input").value.trim(), kind = $("kind-filter").value, brand = $("brand-filter").value;
  if (q) params.set("q", q); if (kind) params.set("kind", kind); if (brand) params.set("manufacturer", brand);
  const data = await api(`/products?${params.toString()}`);
  products = data.items;
  $("catalog-count").textContent = `${data.count} products`;
  $("product-grid").innerHTML = data.items.length ? data.items.map(productCard).join("") : `<div class="empty">No hardware matched your search.</div>`;
}
function populateCompareSelectors() {
  const options = products.length ? products : [];
  const html = options.map(p => `<option value="${p.id}">${escapeHtml(p.name)} · ${p.manufacturer}</option>`).join("");
  ["compare-a","compare-b","compare-c","compare-d"].forEach((id, index) => {
    const select = $(id), previous = select.value;
    select.innerHTML = (index > 1 ? '<option value="">None</option>' : "") + html;
    if (previous && [...select.options].some(o => o.value === previous)) select.value = previous;
  });
  if ($("compare-a").options.length) $("compare-a").selectedIndex = 0;
  if ($("compare-b").options.length > 1) $("compare-b").selectedIndex = 1;
  const prefer = ["rtx-5090", "rx-9070-xt"];
  prefer.forEach((id, i) => {
    const sel = $(`compare-${i === 0 ? "a" : "b"}`);
    if ([...sel.options].some(o => o.value === id)) sel.value = id;
  });
}
async function runComparison() {
  const ids = ["compare-a","compare-b","compare-c","compare-d"].map(id => $(id).value).filter(Boolean);
  if (new Set(ids).size !== ids.length) return toast("Choose different products for each slot.");
  try {
    const query = ids.map(id => `ids=${encodeURIComponent(id)}`).join("&");
    const data = await api(`/compare?${query}`);
    const headings = data.products.map(p => `<th>${escapeHtml(p.name)}</th>`).join("");
    const rows = data.rows.map(row => `<tr><td>${escapeHtml(row.label)}</td>${row.values.map(v => `<td>${escapeHtml(v.display)}</td>`).join("")}</tr>`).join("");
    $("comparison-result").innerHTML = `<div class="comparison"><h3>${data.kind} specification comparison</h3><table class="compare-table"><thead><tr><th>Specification</th>${headings}</tr></thead><tbody>${rows}</tbody></table></div>`;
  
    const selectedIds = ids;
    const gameSel = $("game-select");
    if (gameSel && gameSel.value) {
      loadGameComparison(selectedIds, gameSel.value);
    } else if (gameSel && selectedIds.length >= 2 && selectedIds[0] !== "cpu") {
      gameSel.value = gameSel.options[1]?.value || "";
      if (gameSel.value) loadGameComparison(selectedIds, gameSel.value);
    }

    const benchCat = $("bench-category")?.value || "gaming";
    loadBenchmarkCompare(selectedIds, benchCat);
  } catch (err) { toast(err.message); }
}
document.addEventListener("click", async event => {
  const nav = event.target.closest("[data-view]");
  if (nav) showView(nav.dataset.view);
  const go = event.target.closest("[data-go]");
  if (go) showView(go.dataset.go);
  const kind = event.target.closest("[data-kind]");
  if (kind) { showView("catalog"); $("kind-filter").value = kind.dataset.kind; loadCatalog(); }
  const brand = event.target.closest("[data-brand]");
  if (brand) { showView("catalog"); $("brand-filter").value = brand.dataset.brand; loadCatalog(); }
  const detail = event.target.closest("[data-detail]");
  if (detail) {
    openProductDetails(detail.dataset.detail);
  }
});
$("search-input").addEventListener("input", debounce(loadCatalog, 250));
$("kind-filter").addEventListener("change", loadCatalog);
$("brand-filter").addEventListener("change", loadCatalog);
$("compare-btn").addEventListener("click", runComparison);

  $("game-select")?.addEventListener("change", (e) => {
  const ids = ["compare-a","compare-b","compare-c","compare-d"].map(id => $(id).value).filter(Boolean);
  if (ids.length >= 2) loadGameComparison(ids, e.target.value);
});
function debounce(fn, delay) { let timer; return (...args) => { clearTimeout(timer); timer = setTimeout(() => fn(...args), delay); }; }

(async function init() {
  try {
    await loadOverview();
    const data = await api("/products");
    products = data.items;
    loadGameList();
  } catch (err) { toast(`API error: ${err.message}`); }
})();

async function openProductDetails(productId) {
  const modal = $("details-modal");
  const body = $("details-body");
  modal.classList.remove("hidden");
  body.innerHTML = `<div class="details-sub">Loading specifications…</div>`;

  try {
    const data = await api(`/products/${encodeURIComponent(productId)}/details`);
    body.innerHTML = renderProductDetails(data);
  } catch (err) {
    body.innerHTML = `<div class="details-sub">Error: ${escapeHtml(err.message)}</div>`;
  }
}

function renderProductDetails(data) {
  const p = data.product;
  const header = `
    <div class="details-header">
      <div class="eyebrow">${escapeHtml(p.manufacturer)} · ${escapeHtml(p.kind)} · ${escapeHtml(p.family || "")}</div>
      <h2>${escapeHtml(p.name)}</h2>
      <div class="details-sub">${escapeHtml(p.description || "Detailed hardware specifications and benchmark performance.")}</div>
    </div>`;

  const sectionsHtml = data.sections.map(sec => {
    const rows = sec.rows.map(r => `
      <tr>
        <td class="d-label">${escapeHtml(r.label)}</td>
        <td class="d-val">${escapeHtml(String(r.display))}</td>
        <td class="d-best">${r.best_display ? escapeHtml(r.best_display) : ""}</td>
      </tr>`).join("");
    return `
      <div class="details-section">
        <h3>${escapeHtml(sec.title)}</h3>
        <table class="details-table"><tbody>${rows}</tbody></table>
      </div>`;
  }).join("");

  const benchHtml = data.benchmarks.length ? `
    <div class="details-section">
      <h3>Benchmarks</h3>
      <div class="bench-details-grid">
        ${data.benchmarks.map(b => `
          <div class="bench-details-card">
            <h4>${escapeHtml(b.title)}</h4>
            <ul>
              ${b.rows.map(r => `<li><span>${escapeHtml(r.label)}</span><b>${escapeHtml(r.display)}</b></li>`).join("")}
            </ul>
          </div>`).join("")}
      </div>
    </div>` : "";

  return header + sectionsHtml + benchHtml;
}

document.addEventListener("DOMContentLoaded", () => {
  const modal = $("details-modal");
  const closeBtn = $("details-close");
  if (closeBtn) closeBtn.addEventListener("click", () => modal.classList.add("hidden"));
  if (modal) modal.addEventListener("click", (e) => {
    if (e.target === modal) modal.classList.add("hidden");
  });
});