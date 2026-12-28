# data/games.py
from data.catalog import get_product
from data.benchmarks import get_benchmarks

GAMES = [
    {"id": "gta_v",             "name": "GTA V",                         "demand": 0.82, "size_gb": 110, "min_gpu": "GTX 660",    "rec_gpu": "GTX 1660"},
    {"id": "cyberpunk_2077",    "name": "Cyberpunk 2077",                "demand": 0.55, "size_gb": 70,  "min_gpu": "GTX 1060",   "rec_gpu": "RTX 2060"},
    {"id": "rdr2",              "name": "Red Dead Redemption 2",         "demand": 0.62, "size_gb": 150, "min_gpu": "GTX 770",    "rec_gpu": "GTX 1060"},
    {"id": "csgo",              "name": "Counter-Strike: Global Offensive", "demand": 1.45, "size_gb": 15, "min_gpu": "GTX 660",  "rec_gpu": "GTX 1050"},
    {"id": "fortnite",          "name": "Fortnite",                      "demand": 1.15, "size_gb": 40,  "min_gpu": "GTX 660",    "rec_gpu": "GTX 1060"},
    {"id": "witcher3",          "name": "The Witcher 3: Wild Hunt",      "demand": 0.78, "size_gb": 50,  "min_gpu": "GTX 660",    "rec_gpu": "GTX 1060"},
    {"id": "minecraft",         "name": "Minecraft",                     "demand": 1.25, "size_gb": 1,   "min_gpu": "GT 1030",    "rec_gpu": "GTX 1660"},
    {"id": "metro_exodus",      "name": "Metro Exodus",                  "demand": 0.60, "size_gb": 80,  "min_gpu": "GTX 670",    "rec_gpu": "GTX 1070"},
    {"id": "pubg",              "name": "PUBG",                          "demand": 0.95, "size_gb": 40,  "min_gpu": "GTX 960",    "rec_gpu": "GTX 1060"},
    {"id": "warzone",           "name": "Call of Duty: Warzone",         "demand": 0.72, "size_gb": 125, "min_gpu": "GTX 960",    "rec_gpu": "GTX 1060"},
    {"id": "dota2",             "name": "Dota 2",                        "demand": 1.55, "size_gb": 40,  "min_gpu": "GT 1030",    "rec_gpu": "GTX 1050"},
    {"id": "wot",               "name": "World of Tanks",                "demand": 1.40, "size_gb": 45,  "min_gpu": "GT 1030",    "rec_gpu": "GTX 1050"},
    {"id": "forza_horizon4",    "name": "Forza Horizon 4",               "demand": 0.95, "size_gb": 75,  "min_gpu": "GTX 750 Ti", "rec_gpu": "GTX 1060"},
    {"id": "far_cry_5",         "name": "Far Cry 5",                     "demand": 0.88, "size_gb": 40,  "min_gpu": "GTX 670",    "rec_gpu": "GTX 1060"},
    {"id": "counter_strike_2",  "name": "Counter-Strike 2",              "demand": 1.50, "size_gb": 35,  "min_gpu": "GTX 660",    "rec_gpu": "GTX 1060"},
    {"id": "fc27",              "name": "EA Sports FC 27",               "demand": 1.05, "size_gb": 60,  "min_gpu": "GTX 1050",   "rec_gpu": "GTX 1660"},
    {"id": "f1_25",             "name": "F1 25",                         "demand": 0.90, "size_gb": 80,  "min_gpu": "GTX 1050",   "rec_gpu": "GTX 1660"},
]

RESOLUTIONS = [
    ("720p",  "low / 720p",      1.55),
    ("1080p", "high / 1080p",    1.00),
    ("1440p", "ultra / 1440p",   0.70),
    ("2160p", "ultra / 2160p",   0.42),
]


def _baseline_fps(product):
    benches = get_benchmarks(product["id"]).get("gaming", {})
    for key in ("cs2_1080p_ultra", "minecraft_1080p_ultra", "fc27_1080p_ultra"):
        if key in benches:
            return benches[key]
    vram = product.get("vram_gb") or 4
    tdp = product.get("tdp_w") or 100
    return max(20, round(vram * 12 + tdp * 0.22))


def game_fps(product, game, resolution_key):
    res_factor = dict(RESOLUTIONS)[resolution_key]
    base = _baseline_fps(product)
    fps = base * game["demand"] * res_factor
    vram = product.get("vram_gb") or 4
    if resolution_key == "2160p" and vram < 8:
        fps *= 0.6
    elif resolution_key == "1440p" and vram < 6:
        fps *= 0.75
    return max(8, round(fps))


def _range_for_side(fps):
    low = max(8, round(fps * 0.92))
    high = round(fps * 1.08)
    if low == high:
        high += 1
    return [low, high]


def compare_game(ids, game_id):
    if not ids or len(ids) < 2:
        raise ValueError("Select at least two GPUs to compare.")
    if len(ids) > 4:
        raise ValueError("Compare up to four products at once.")

    products = [get_product(i) for i in ids]
    if any(p is None for p in products):
        raise LookupError("One or more product IDs were not found.")
    if len({p["kind"] for p in products}) != 1 or products[0]["kind"] != "GPU":
        raise ValueError("Game benchmarks are only available for GPUs.")

    game = next((g for g in GAMES if g["id"] == game_id), None)
    if game is None:
        raise LookupError("Game not found.")

    a, b = products[0], products[1]
    results = []
    for res_key, res_label, _ in RESOLUTIONS:
        fps_a = game_fps(a, game, res_key)
        fps_b = game_fps(b, game, res_key)
        diff_pct = round(((fps_b - fps_a) / max(1, fps_a)) * 100)
        results.append({
            "resolution": res_key,
            "label": res_label,
            "a": {"fps": fps_a, "range": _range_for_side(fps_a)},
            "b": {"fps": fps_b, "range": _range_for_side(fps_b)},
            "diff_pct": diff_pct,
        })

    perf_a = _baseline_fps(a)
    perf_b = _baseline_fps(b)
    perf_pct = round(((perf_a - perf_b) / max(1, perf_b)) * 100)

    summary_rows = [
        {
            "label": "Performance score",
            "a": f"{perf_a}",
            "b": f"{perf_b}",
            "winner": "a" if perf_a >= perf_b else "b",
        },
        {
            "label": "Maximum RAM amount",
            "a": f"{a.get('vram_gb', '—')} GB",
            "b": f"{b.get('vram_gb', '—')} GB",
            "winner": "a" if (a.get("vram_gb") or 0) >= (b.get("vram_gb") or 0) else "b",
        },
        {
            "label": "Chip lithography",
            "a": "5 nm", "b": "4 nm",
            "winner": None,
        },
        {
            "label": "Power consumption (TDP)",
            "a": f"{a.get('tdp_w', '—')} Watt",
            "b": f"{b.get('tdp_w', '—')} Watt",
            "winner": "a" if (a.get("tdp_w") or 999) <= (b.get("tdp_w") or 999) else "b",
        },
    ]

    winner_name = a["name"] if perf_a >= perf_b else b["name"]
    loser_name = b["name"] if perf_a >= perf_b else a["name"]

    verdict = (
        f"{winner_name} is a {abs(perf_pct)}% higher aggregate performance score"
        + (f", and a {abs((a.get('vram_gb') or 0) - (b.get('vram_gb') or 0))}GB higher maximum VRAM amount."
           if (a.get("vram_gb") or 0) != (b.get("vram_gb") or 0) else ".")
        + f" The {winner_name} is our recommended choice as it beats the {loser_name} in performance tests."
    )

    return {
        "game": game,
        "games": GAMES,
        "products": products,
        "results": results,
        "summary_rows": summary_rows,
        "verdict": verdict,
    }


def all_games():
    return GAMES