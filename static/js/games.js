// static/js/games.js
const GAME_API = "/api";

function gameEscape(v) {
  return String(v).replace(/[&<>"']/g, c => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#039;"
  }[c]));
}

async function loadGameList() {
  try {
    const res = await fetch(`${GAME_API}/games`);
    const data = await res.json();
    const sel = document.getElementById("game-select");
    if (!sel) return;

    // Keep placeholder, then list games from backend
    sel.innerHTML = `<option value="">Choose a game…</option>` +
      data.games.map(g => `<option value="${g.id}">${gameEscape(g.name)}</option>`).join("");
  } catch (e) {
    console.error("Failed to load games:", e);
  }
}

async function loadGameComparison(ids, gameId) {
  const wrap = document.getElementById("game-compare-result");
  const cardsWrap = document.getElementById("game-fps-cards");

  // Hard guard: must have 2 valid ids and a non-empty gameId
  const cleanIds = (ids || []).filter(Boolean).slice(0, 2);
  if (!gameId || cleanIds.length < 2) {
    if (wrap) wrap.innerHTML = "";
    if (cardsWrap) cardsWrap.innerHTML = "";
    return;
  }

  const pairNames = document.getElementById("game-pair-names");
  if (pairNames) {
    pairNames.textContent = `${cleanIds[0]} and ${cleanIds[1]}`;
  }

  if (wrap) wrap.innerHTML = `<p class="game-fps-sub">Loading results…</p>`;

  try {
    const q = cleanIds.map(id => `ids=${encodeURIComponent(id)}`).join("&");
    const url = `${GAME_API}/compare/game?${q}&game=${encodeURIComponent(gameId)}`;
    const res = await fetch(url);

    if (!res.ok) {
      const err = await res.json().catch(() => ({ detail: res.statusText }));
      throw new Error(err.detail || `Request failed (${res.status})`);
    }

    const data = await res.json();

    // Clear loading text
    if (wrap) wrap.innerHTML = "";

    // Render the bottom resolution cards (defined in benchmarks.js)
    if (typeof renderGameResolutionCards === "function") {
      renderGameResolutionCards(data);
    }
  } catch (err) {
    console.error("Game compare error:", err);
    if (wrap) wrap.innerHTML = `<p class="game-fps-sub">${gameEscape(err.message)}</p>`;
    if (cardsWrap) cardsWrap.innerHTML = "";
  }
}

window.loadGameList = loadGameList;
window.loadGameComparison = loadGameComparison;