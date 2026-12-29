// static/js/benchmarks.js
const BENCH_API = "/api";

function benchEscape(v) {
  return String(v).replace(/[&<>"']/g, c => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#039;"
  }[c]));
}

function renderGameResolutionCards(data) {
  const wrap = document.getElementById("game-fps-cards");
  const title = document.getElementById("bench-game-title");
  const subtitle = document.getElementById("bench-game-subtitle");
  if (!wrap) return;

  const products = data.products || [];
  const a = products[0];
  const b = products[1];

  if (title) title.textContent = `${data.game?.name || "Game"} — Resolution Breakdown`;
  if (subtitle) {
    subtitle.textContent =
      `Average FPS ranges for ${products.map(p => p.name).join(" vs ")} ` +
      `(approximations; varies by OS and settings).`;
  }

  if (!data.results || !data.results.length || !a || !b) {
    wrap.innerHTML = `<div class="game-fps-empty">No resolution data for this game.</div>`;
    return;
  }

  wrap.innerHTML = data.results.map(res => {
    const diff = res.diff_pct;
    const diffClass = diff >= 0 ? "" : "negative";
    const diffText = diff === 0 ? "" : `${diff > 0 ? "+" : ""}${diff}%`;

    const cardA = `
      <div class="game-fps-card">
        <div class="fps-product-name">${benchEscape(a.name)}</div>
        <div class="fps-res-label">${benchEscape(res.label)}</div>
        <div class="fps-res-range">${res.a.range[0]}–${res.a.range[1]}</div>
      </div>`;

    const cardB = `
      <div class="game-fps-card">
        <div class="fps-product-name">${benchEscape(b.name)}</div>
        <div class="fps-res-label">${benchEscape(res.label)}</div>
        <div class="fps-res-range">${res.b.range[0]}–${res.b.range[1]}</div>
        ${diffText ? `<div class="fps-res-diff ${diffClass}">${diffText}</div>` : ""}
      </div>`;

    return cardA + cardB;
  }).join("");
}

window.renderGameResolutionCards = renderGameResolutionCards;