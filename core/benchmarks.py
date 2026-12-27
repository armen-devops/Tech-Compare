from data.catalog import get_product
from data.benchmarks import get_benchmarks

BENCHMARK_META = {
        "gaming": {
        "label": "Gaming (FPS)",
        "unit": "fps",
        "tests": {
            "cs2_1080p_ultra": "CS2 — 1080p Ultra",
            "cs2_1440p_ultra": "CS2 — 1440p Ultra",
            "cs2_4k_ultra": "CS2 — 4K Ultra",
            "minecraft_1080p_ultra": "Minecraft — 1080p Ultra",
            "minecraft_1440p_ultra": "Minecraft — 1440p Ultra",
            "minecraft_4k_ultra": "Minecraft — 4K Ultra",
            "fc27_1080p_ultra": "EA FC 27 — 1080p Ultra",
            "fc27_1440p_ultra": "EA FC 27 — 1440p Ultra",
            "fc27_4k_ultra": "EA FC 27 — 4K Ultra",
            "f1_25_1080p_ultra": "F1 25 — 1080p Ultra",
            "f1_25_1440p_ultra": "F1 25 — 1440p Ultra",
            "f1_25_4k_ultra": "F1 25 — 4K Ultra",
            "cod_warzone_1440p_high": "COD Warzone — 1440p High",
            "valorant_1080p_ultra": "Valorant — 1080p Ultra",
            "valorant_1440p_ultra": "Valorant — 1440p Ultra",
            "valorant_4k_ultra": "Valorant — 4K Ultra",
            "gta5_1080p_ultra": "GTA V — 1080p Ultra",
            "gta5_1440p_ultra": "GTA V — 1440p Ultra",
            "gta5_4k_ultra": "GTA V — 4K Ultra",
            "dota2_1080p_ultra": "Dota 2 — 1080p Ultra",
            "dota2_1440p_ultra": "Dota 2 — 1440p Ultra",
            "dota2_4k_ultra": "Dota 2 — 4K Ultra",
            "rdr2_1080p_ultra": "Red Dead Redemption 2 — 1080p Ultra",
            "rdr2_1440p_ultra": "Red Dead Redemption 2 — 1440p Ultra",
            "rdr2_4k_ultra": "Red Dead Redemption 2 — 4K Ultra",
        },
    },
    "synthetic": {
        "label": "Synthetic",
        "unit": "pts",
        "tests": {
            "3dmark_timespy": "3DMark Time Spy",
            "geekbench_compute": "Geekbench Compute",
            "cinebench_r23_multi": "Cinebench R23 Multi",
            "cinebench_r23_single": "Cinebench R23 Single",
            "geekbench_6_multi": "Geekbench 6 Multi",
        },
    },
    "compute": {
        "label": "Compute / Productivity",
        "unit": "score",
        "tests": {
            "blender_optix_score": "Blender (OptiX)",
            "blender_hip_score": "Blender (HIP)",
            "stable_diffusion_it_s": "Stable Diffusion (s/image)",
        },
    },
}


def benchmark_categories():
    """Categories + test labels/units for the frontend."""
    return {
        cat: {"label": meta["label"], "unit": meta["unit"], "tests": meta["tests"]}
        for cat, meta in BENCHMARK_META.items()
    }


def get_item_benchmarks(item_id: str):
    product = get_product(item_id)
    if product is None:
        raise LookupError(f"Product '{item_id}' not found")
    return {
        "item_id": item_id,
        "name": product.get("name", item_id),
        "kind": product.get("kind"),
        "benchmarks": get_benchmarks(item_id),
    }


def compare_benchmarks(item_ids, category: str | None = None):
    """Mirror of comparator.compare_products, but for benchmark rows."""
    if not item_ids or len(item_ids) < 2:
        raise ValueError("Select at least two products to compare benchmarks for.")
    if len(item_ids) > 4:
        raise ValueError("You can compare up to four products at once.")

    products = [get_product(pid) for pid in item_ids]
    if any(p is None for p in products):
        raise LookupError("One or more product IDs were not found.")
    if len({p["kind"] for p in products}) != 1:
        raise ValueError("CPU and GPU products cannot be compared together.")

    cats = [category] if category else list(BENCHMARK_META.keys())
    rows = []

    for cat in cats:
        meta = BENCHMARK_META.get(cat, {})
        test_labels = meta.get("tests", {})
        test_keys = []
        for pid in item_ids:
            for k in get_benchmarks(pid).get(cat, {}):
                if k not in test_keys:
                    test_keys.append(k)

        for test_key in test_keys:
            values = []
            for pid in item_ids:
                score = get_benchmarks(pid).get(cat, {}).get(test_key)
                values.append({
                    "product_id": pid,
                    "value": score,
                    "display": f"{score} {meta.get('unit', '')}".strip() if score is not None else "N/A",
                })
            rows.append({
                "category": cat,
                "test": test_key,
                "label": test_labels.get(test_key, test_key),
                "unit": meta.get("unit", ""),
                "values": values,
            })

    return {"category": category or "all", "products": products, "rows": rows}


def gaming_scores(item_ids=None):
    """Flat gaming FPS table — handy for charts and /rank."""
    from data.benchmarks import all_benchmarks
    data = all_benchmarks() if item_ids is None else {i: get_benchmarks(i) for i in item_ids}
    out = []
    for item_id, cats in data.items():
        gaming = cats.get("gaming", {})
        if gaming:
            out.append({
                "item_id": item_id,
                "scores": gaming,
                "avg_1440p": round(
                    sum(v for k, v in gaming.items() if "1440p" in k) /
                    max(1, sum(1 for k in gaming if "1440p" in k)), 1
                ),
            })
    return out