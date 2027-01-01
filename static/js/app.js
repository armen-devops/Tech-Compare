// static/js/app.js
const API = "/api";
let products = [];
let compareSelected = [];
const $ = (id) => document.getElementById(id);

async function api(path) {
  const response = await fetch(`${API}${path}`);
  const data = await response.json();
  if (!response.ok) throw new Error(data.detail || "Request failed");
  return data;
}

function toast(message) {
  const el = $("toast");
  if (!el) return;
  el.textContent = message;
  el.classList.add("show");
  setTimeout(() => el.classList.remove("show"), 2300);
}

function showView(name) {
  document.querySelectorAll(".view").forEach(v => v.classList.add("hidden"));
  $(`${name}-view`)?.classList.remove("hidden");
  document.querySelectorAll(".nav[data-view]").forEach(b =>
    b.classList.toggle("active", b.dataset.view === name)
  );
  const titleEl = $("page-title").textContent =
    name === "dashboard" ? "Dashboard" :
    name === "catalog" ? "Hardware catalog" :
    name === "compare" ? "Compare hardware" : "Settings";

  if (name === "catalog") loadCatalog();
  if (name === "compare") {
    populateCompareSelectors();
    syncGameSelectState();
  }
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
  return String(value).replace(/[&<>"']/g, c => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#039;"
  }[c]));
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
  const q = $("search-input").value.trim();
  const kind = $("kind-filter").value;
  const brand = $("brand-filter").value;
  if (q) params.set("q", q);
  if (kind) params.set("kind", kind);
  if (brand) params.set("manufacturer", brand);

  const data = await api(`/products?${params.toString()}`);
  // Keep full product list intact for compare dropdown even if catalog is filtered!
  if (!q && !kind && !brand) {
    products = data.items;
  } else if (!products.length) {
    products = data.items;
  }
  $("catalog-count").textContent = `${data.count} products`;
  $("product-grid").innerHTML = data.items.length
    ? data.items.map(productCard).join("")
    : `<div class="empty">No hardware matched your search.</div>`;
}

// ===================== SEARCHABLE COMPARE PICKER =====================

function renderSelectedChips() {
  const row = $("compare-selected-row");
  if (!row) return;

  if (!compareSelected.length) {
    row.innerHTML = `<span class="muted" style="font-size:.85rem">No products selected yet — search below to add up to 4.</span>`;
  } else {
    row.innerHTML = compareSelected.map(p => `
      <span class="compare-chip">
        <span class="chip-kind">${escapeHtml(p.kind)}</span>
        <span>${escapeHtml(p.name)}</span>
        <button type="button" class="chip-remove" data-remove="${p.id}" aria-label="Remove">✕</button>
      </span>`).join("");
  }

  syncGameSelectState();
}

function openCompareDropdown() {
  $("compare-dropdown-menu")?.classList.remove("hidden");
  renderCompareDropdownList($("compare-search-input")?.value || "");
}

function closeCompareDropdown() {
  $("compare-dropdown-menu")?.classList.add("hidden");
}

function renderCompareDropdownList(query) {
  const list = $("compare-dropdown-list");
  const title = $("compare-group-title");
  if (!list) return;

  const q = (query || "").trim().toLowerCase();
  const selectedIds = new Set(compareSelected.map(p => p.id));
  const lockedKind = compareSelected[0]?.kind || null;

  let matches = products.filter(p => {
    if (selectedIds.has(p.id)) return false;
    if (lockedKind && p.kind !== lockedKind) return false;
    if (!q) return true;
    return (
      (p.name || "").toLowerCase().includes(q) ||
      (p.manufacturer || "").toLowerCase().includes(q) ||
      (p.family || "").toLowerCase().includes(q) ||
      (p.architecture || "").toLowerCase().includes(q) ||
      (p.kind || "").toLowerCase().includes(q)
    );
  }).slice(0, 60);

  if (title) {
    title.textContent = lockedKind
      ? `${lockedKind}s only (clear selection to switch type)`
      : "GPUs & CPUs";
  }

  if (!matches.length) {
    list.innerHTML = `<div class="compare-dropdown-empty">No matching hardware found. Try another name.</div>`;
    return;
  }

  list.innerHTML = matches.map(p => {
    const logoClass = p.manufacturer === "NVIDIA" ? "nvidia" :
                      p.manufacturer === "AMD" ? "amd" : "intel";
    const logoText = p.manufacturer === "NVIDIA" ? "NV" :
                     p.manufacturer === "AMD" ? "A" : "in";
    return `
      <div class="compare-dropdown-item" data-pick="${p.id}">
        <span class="brand-logo ${logoClass}">${logoText}</span>
        <span>${escapeHtml(p.name)}</span>
        <span class="chip-kind" style="margin-left:auto">${escapeHtml(p.kind)}</span>
      </div>`;
  }).join("");
}

function addCompareProduct(productId) {
  if (compareSelected.length >= 4) {
    toast("You can compare up to 4 products at once.");
    return;
  }
  const p = products.find(x => x.id === productId);
  if (!p) return;
  if (compareSelected.some(x => x.id === productId)) return;
  if (compareSelected.length && compareSelected[0].kind !== p.kind) {
    toast(`Cannot mix ${compareSelected[0].kind} and ${p.kind}. Click "Clear selection" to switch type.`);
    return;
  }
  compareSelected.push(p);
  renderSelectedChips();
  closeCompareDropdown();
  const input = $("compare-search-input");
  if (input) { input.value = ""; input.focus(); }
}

function removeCompareProduct(productId) {
  compareSelected = compareSelected.filter(p => p.id !== productId);
  renderSelectedChips();
  renderCompareDropdownList($("compare-search-input")?.value || "");
}

function selectedCompareIds() {
  return compareSelected.map(p => p.id);
}

function populateCompareSelectors() {
  // Preload GPUs if nothing is selected yet
  if (!compareSelected.length) {
    const prefer = ["rtx-5090", "rx-9070-xt"];
    compareSelected = prefer
      .map(id => products.find(p => p.id === id))
      .filter(Boolean);
  }
  renderSelectedChips();
  renderCompareDropdownList("");
}

// ---- GPU-only subset for game comparison ----
function selectedGpuIds() {
  return compareSelected.filter(p => p.kind === "GPU").map(p => p.id);
}

function syncGameSelectState() {
  const gpuIds = selectedGpuIds();
  const gameSel = $("game-select");
  if (!gameSel) return;

  const allGpu = compareSelected.length >= 2 && compareSelected.every(p => p.kind === "GPU");
  gameSel.disabled = !allGpu;

  const pairNames = $("game-pair-names");
  if (pairNames) {
    pairNames.textContent = allGpu
      ? compareSelected.map(p => p.name).join(" and ")
      : "the selected GPUs";
  }

  if (!allGpu) {
    if ($("game-compare-result")) $("game-compare-result").innerHTML = "";
    if ($("game-fps-cards")) $("game-fps-cards").innerHTML = "";
  }
}

async function runComparison() {
  const ids = selectedCompareIds();
  if (ids.length < 2) return toast("Add at least two products to compare.");
  if (new Set(ids).size !== ids.length) return toast("Duplicate products selected.");

  try {
    const query = ids.map(id => `ids=${encodeURIComponent(id)}`).join("&");
    const data = await api(`/compare?${query}`);

    const headings = data.products.map(p => `<th>${escapeHtml(p.name)}</th>`).join("");
    const rows = data.rows.map(row =>
      `<tr><td>${escapeHtml(row.label)}</td>${row.values.map(v =>
        `<td>${escapeHtml(v.display)}</td>`
      ).join("")}</tr>`
    ).join("");

    $("comparison-result").innerHTML =
      `<div class="comparison"><h3>${data.kind} specification comparison</h3>` +
      `<table class="compare-table"><thead><tr><th>Specification</th>${headings}</tr></thead>` +
      `<tbody>${rows}</tbody></table></div>`;

    // Game comparison (GPUs only)
    const allGpu = compareSelected.length >= 2 && compareSelected.every(p => p.kind === "GPU");
    const gpuIds = selectedGpuIds();
    const gameSel = $("game-select");

    if (gameSel && allGpu) {
      if (!gameSel.value) {
        const firstGame = [...gameSel.options].find(o => o.value);
        if (firstGame) gameSel.value = firstGame.value;
      }
      if (gameSel.value) loadGameComparison(gpuIds, gameSel.value);
    } else {
      if ($("game-compare-result")) {
        $("game-compare-result").innerHTML =
          `<p class="game-fps-sub">Game benchmarks are available when two or more GPUs are selected.</p>`;
      }
      if ($("game-fps-cards")) $("game-fps-cards").innerHTML = "";
    }
  } catch (err) {
    toast(err.message);
  }
}

// ===================== PRODUCT DETAILS MODAL =====================

async function openProductDetails(productId) {
  const modal = $("details-modal");
  const body = $("details-body");
  if (!modal || !body) return;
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

function closeProductDetails() {
  $("details-modal")?.classList.add("hidden");
}

// ===================== SIDEBAR COLLAPSE =====================

function initSidebarToggle() {
  const sidebar = $("sidebar");
  const toggle = $("sidebar-toggle");
  const textEl = toggle?.querySelector(".toggle-text");
  if (!sidebar || !toggle) return;

  const sync = () => {
    const collapsed = sidebar.classList.contains("collapsed");
    toggle.title = collapsed ? "Expand sidebar" : "Collapse sidebar";
    toggle.setAttribute("aria-label", toggle.title);
    if (textEl) textEl.textContent = collapsed ? "Expand" : "Collapse";
  };

  if (localStorage.getItem("tc_sidebar_collapsed") === "1") {
    sidebar.classList.add("collapsed");
    document.body.classList.add("sidebar-collapsed");
  }
  sync();

  toggle.addEventListener("click", () => {
    const collapsed = sidebar.classList.toggle("collapsed");
    document.body.classList.toggle("sidebar-collapsed", collapsed);
    localStorage.setItem("tc_sidebar_collapsed", collapsed ? "1" : "0");
    sync();
  });
}

// ===================== SETTINGS & THEME =====================

function resolveTheme(choice) {
  if (choice === "system") {
    return window.matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark";
  }
  return choice === "light" ? "light" : "dark";
}

function applyTheme(choice) {
  const resolved = resolveTheme(choice);
  document.documentElement.setAttribute("data-theme", resolved);
  document.documentElement.setAttribute("data-theme-choice", choice);
  localStorage.setItem("tc_theme", choice);

  document.querySelectorAll("[data-theme-choice]").forEach(btn => {
    btn.classList.toggle("active", btn.dataset.themeChoice === choice);
  });
}

function initSettings() {
  const settingsBtn = $("settings-toggle");
  if (settingsBtn) {
    settingsBtn.addEventListener("click", () => showView("settings"));
  }

  document.querySelectorAll("[data-theme-choice]").forEach(btn => {
    btn.addEventListener("click", () => applyTheme(btn.dataset.themeChoice));
  });

  const savedChoice = localStorage.getItem("tc_theme") || "dark";
  applyTheme(savedChoice);

  // React live if user picks System and OS theme changes
  window.matchMedia("(prefers-color-scheme: light)").addEventListener("change", () => {
    if ((localStorage.getItem("tc_theme") || "dark") === "system") {
      applyTheme("system");
    }
  });
}

// ===================== EVENT LISTENERS =====================

document.addEventListener("click", async event => {
  const nav = event.target.closest("[data-view]");
  if (nav) showView(nav.dataset.view);

  const go = event.target.closest("[data-go]");
  if (go) showView(go.dataset.go);

  // Sidebar category click: if on compare view, keep compare and pre-filter type; else go to catalog
  const kind = event.target.closest("[data-kind]");
  if (kind) {
    const selectedKind = kind.dataset.kind;
    const onCompare = !$("compare-view")?.classList.contains("hidden");
    if (onCompare) {
      // Switch comparison type directly!
      compareSelected = [];
      renderSelectedChips();
      $("comparison-result").innerHTML = "";
      if ($("game-compare-result")) $("game-compare-result").innerHTML = "";
      if ($("game-fps-cards")) $("game-fps-cards").innerHTML = "";
      renderCompareDropdownList("");
      toast(`Comparison switched to ${selectedKind}s — search above to add models.`);
      $("compare-search-input")?.focus();
    } else {
      showView("catalog");
      $("kind-filter").value = selectedKind;
      loadCatalog();
    }
  }

  const brand = event.target.closest("[data-brand]");
  if (brand) {
    showView("catalog");
    $("brand-filter").value = brand.dataset.brand;
    loadCatalog();
  }

  const detail = event.target.closest("[data-detail]");
  if (detail) openProductDetails(detail.dataset.detail);

  const closeBtn = event.target.closest("#details-close");
  if (closeBtn) closeProductDetails();

  if (event.target.id === "details-modal") closeProductDetails();

  if (!event.target.closest(".compare-dropdown") && !event.target.closest("#compare-dropdown-toggle")) {
    closeCompareDropdown();
  }

  const removeBtn = event.target.closest("[data-remove]");
  if (removeBtn) removeCompareProduct(removeBtn.dataset.remove);
});

$("search-input")?.addEventListener("input", debounce(loadCatalog, 250));
$("kind-filter")?.addEventListener("change", loadCatalog);
$("brand-filter")?.addEventListener("change", loadCatalog);
$("compare-btn")?.addEventListener("click", runComparison);

$("game-select")?.addEventListener("change", (e) => {
  const gpuIds = selectedGpuIds();
  const allGpu = compareSelected.length >= 2 && compareSelected.every(p => p.kind === "GPU");
  if (!allGpu || gpuIds.length < 2) {
    if ($("game-compare-result")) {
      $("game-compare-result").innerHTML =
        `<p class="game-fps-sub">Select at least two GPUs to compare game performance.</p>`;
    }
    if ($("game-fps-cards")) $("game-fps-cards").innerHTML = "";
    return;
  }
  if (e.target.value) loadGameComparison(gpuIds, e.target.value);
  else {
    if ($("game-compare-result")) $("game-compare-result").innerHTML = "";
    if ($("game-fps-cards")) $("game-fps-cards").innerHTML = "";
  }
});

$("compare-search-input")?.addEventListener("focus", openCompareDropdown);
$("compare-search-input")?.addEventListener("input", (e) => {
  openCompareDropdown();
  renderCompareDropdownList(e.target.value);
});
$("compare-dropdown-toggle")?.addEventListener("click", () => {
  const menu = $("compare-dropdown-menu");
  if (menu?.classList.contains("hidden")) openCompareDropdown();
  else closeCompareDropdown();
});
$("compare-dropdown-list")?.addEventListener("click", (e) => {
  const item = e.target.closest("[data-pick]");
  if (item) addCompareProduct(item.dataset.pick);
});
$("compare-clear-btn")?.addEventListener("click", () => {
  compareSelected = [];
  renderSelectedChips();
  $("comparison-result").innerHTML = "";
  if ($("game-compare-result")) $("game-compare-result").innerHTML = "";
  if ($("game-fps-cards")) $("game-fps-cards").innerHTML = "";
  renderCompareDropdownList("");
});

function debounce(fn, delay) {
  let timer;
  return (...args) => {
    clearTimeout(timer);
    timer = setTimeout(() => fn(...args), delay);
  };
}

(async function init() {
  try {
    await loadOverview();
    const data = await api("/products");
    products = data.items;
    loadGameList();
    populateCompareSelectors();
    initSidebarToggle();
    initSettings();
  } catch (err) {
    toast(`API error: ${err.message}`);
  }
})();