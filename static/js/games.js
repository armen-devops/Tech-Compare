const GAME_API = "/api";

function gameEscape(v) {
  return String(v).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#039;"}[c]));
}

async function loadGameList() {
  try {
    const res = await fetch(`${GAME_API}/games`);
    const data = await res.json();
    const sel = document.getElementById("game-select");
    if (!sel) return;
    sel.innerHTML = `<option value="">Choose a game…</option>` +
      data.games.map(g => `<option value="${g.id}">${gameEscape(g.name)}</option>`).join("");
  } catch (e) { console.error(e); }
}

async function loadGameComparison(ids, gameId) {
  const wrap = document.getElementById("game-compare-result");
  if (!wrap) return;

  const pairNames = document.getElementById("game-pair-names");
  if (pairNames && ids.length >= 2) {
    pairNames.textContent = `${ids[0]} and ${ids[1]}`;
  }

  if (!gameId || ids.length < 2) {
    wrap.innerHTML = "";
    return;
  }

  wrap.innerHTML = `<p class="game-fps-sub">Loading ${gameEscape(gameId)} results…</p>`;

  try {
    const q = ids.map(id => `ids=${encodeURIComponent(id)}`).join("&");
    const res = await fetch(`${GAME_API}/compare/game?${q}&game=${encodeURIComponent(gameId)}`);
    if (!res.ok) {
      const err = await res.json().catch(() => ({ detail: res.statusText }));
      throw new Error(err.detail || "Failed to compare game");
    }
    const data = await res.json();
    renderGameComparison(data);
  } catch (err) {
    wrap.innerHTML = `<p class="game-fps-sub">${gameEscape(err.message)}</p>`;
  }
}

function renderGameComparison(data) {
  const wrap = document.getElementById("game-compare-result");
  if (!wrap) return;

  const [a, b] = data.products;
  const maxFps = Math.max(...data.results.flatMap(r => [r.a.fps, r.b.fps]));
  const resCards = data.results.map(r => {
    const diff = r.diff_pct;
    const diffClass = diff >= 0 ? "positive" : "negative";
    const diffText = diff === 0 ? "" : `${diff > 0 ? "+" : ""}${diff}%`;
    return `
      <div class="game-res-card">
        <div class="res-label">${gameEscape(r.label)}</div>
        <div class="res-range">
          ${r.a.range[0]}–${r.a.range[1]}
          ${diffText ? `<span class="game-res-diff ${diffClass}">${diffText}</span>` : ""}
        </div>
      </div>`;
  }).join("");

  const summaryRows = data.summary_rows.map(row => {
    const aCls = row.winner === "a" ? "win" : "lose";
    const bCls = row.winner === "b" ? "win" : "lose";
    return `<tr>
      <td>${gameEscape(row.label)}</td>
      <td class="${aCls}">${gameEscape(row.a)}</td>
      <td class="${bCls}">${gameEscape(row.b)}</td>
    </tr>`;
  }).join("");

  wrap.innerHTML = `
    <div class="game-fps-header">FPS in ${gameEscape(data.game.name)}</div>
    <div class="game-fps-sub">Average Frames per second in ${gameEscape(data.game.name)} with ${gameEscape(a.name)} and ${gameEscape(b.name)} (according to our approximations). Frames per second may vary depending on operating system and other factors.</div>

    <div class="game-bar-wrap">
      <div class="game-bar-row">
        <div class="game-bar-name">${gameEscape(a.name)}</div>
        <div class="game-bar-track"><div class="game-bar-fill a" style="width:${(data.results[1].a.fps / maxFps) * 100}%"></div></div>
        <div class="game-bar-value">${data.results[1].a.fps} FPS</div>
      </div>
      <div class="game-bar-row">
        <div class="game-bar-name">${gameEscape(b.name)}</div>
        <div class="game-bar-track"><div class="game-bar-fill b" style="width:${(data.results[1].b.fps / maxFps) * 100}%"></div></div>
        <div class="game-bar-value">${data.results[1].b.fps} FPS</div>
      </div>
    </div>
    <div class="game-resolution-grid">${resCards}</div>

    <div class="pros-cons-summary">
      <h3>Pros &amp; cons summary</h3>
      <table class="pros-table">
        <thead>
          <tr><th>Spec</th><th>${gameEscape(a.name)}</th><th>${gameEscape(b.name)}</th></tr>
        </thead>
        <tbody>${summaryRows}</tbody>
      </table>
      <div class="verdict-text">${gameEscape(data.verdict)}</div>
    </div>`;
}

window.loadGameList = loadGameList;
window.loadGameComparison = loadGameComparison;