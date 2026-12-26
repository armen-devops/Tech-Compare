from data.catalog import all_products, get_product
from data.benchmarks import get_benchmarks
from core.benchmarks import BENCHMARK_META

GPU_DETAIL_FIELDS = [
    ("Primary details", [
        ("Architecture", "architecture", ""),
        ("GPU code name", "code_name", ""),
        ("Market segment", "market_segment", "Desktop"),
        ("Release date", "release_year", ""),
        ("Launch price (MSRP)", "msrp_usd", "$"),
        ("Place in the ranking", "rank", ""),
        ("Power efficiency", "power_efficiency", "/100"),
    ]),
    ("Detailed specifications", [
        ("Pipelines / Shader cores", "shader_cores", ""),
        ("Core clock speed", "base_clock_mhz", "MHz"),
        ("Boost clock speed", "boost_clock_mhz", "MHz"),
        ("Number of transistors", "transistors_million", "million"),
        ("Manufacturing process", "process_nm", "nm"),
        ("Power consumption (TDP)", "tdp_w", "Watt"),
        ("Texture fill rate", "texture_fill_rate", ""),
        ("Floating-point processing power", "tflops", "TFLOPS"),
        ("ROPs", "rops", ""),
        ("TMUs", "tmus", ""),
        ("Ray tracing", "ray_tracing", ""),
        ("Upscaling", "upscaling", ""),
    ]),
    ("Form factor & compatibility", [
        ("Interface", "interface", ""),
        ("Length", "length_mm", "mm"),
        ("Width / Slot", "slot_width", ""),
        ("Supplementary power connectors", "power_connectors", "None"),
    ]),
    ("VRAM capacity and type", [
        ("Memory type", "memory_type", ""),
        ("Maximum RAM amount", "vram_gb", "GB"),
        ("Memory bus width", "memory_bus_bits", "Bit"),
        ("Memory clock speed", "memory_clock_mhz", "MHz"),
        ("Memory bandwidth", "memory_bandwidth_gbs", "GB/s"),
        ("Shared memory", "shared_memory", ""),
    ]),
    ("Connectivity and outputs", [
        ("Display connectors", "display_outputs", ""),
        ("HDMI", "hdmi", ""),
    ]),
    ("API and SDK support", [
        ("DirectX", "directx", ""),
        ("Shader Model", "shader_model", ""),
        ("OpenGL", "opengl", ""),
        ("OpenCL", "opencl", ""),
        ("Vulkan", "vulkan", ""),
        ("CUDA", "cuda", ""),
    ]),
]

CPU_DETAIL_FIELDS = [
    ("Primary details", [
        ("Architecture", "architecture", ""),
        ("Series / family", "family", ""),
        ("Market segment", "market_segment", "Desktop"),
        ("Release year", "release_year", ""),
        ("Socket", "socket", ""),
        ("Place in the ranking", "rank", ""),
    ]),
    ("Detailed specifications", [
        ("Cores", "cores", ""),
        ("Threads", "threads", ""),
        ("Base clock", "base_clock_ghz", "GHz"),
        ("Boost clock", "boost_clock_ghz", "GHz"),
        ("Cache", "cache_mb", "MB"),
        ("Manufacturing process", "process_nm", "nm"),
        ("Power consumption (TDP)", "tdp_w", "Watt"),
        ("Integrated graphics", "integrated_graphics", ""),
    ]),
    ("Compatibility & memory", [
        ("Socket", "socket", ""),
        ("Memory support", "memory_support", ""),
        ("PCIe lanes", "pcie_lanes", ""),
    ]),
    ("API and instruction sets", [
        ("Instruction sets", "instruction_sets", ""),
        ("Virtualization", "virtualization", ""),
    ]),
]


def _find_catalog_best(products, key, kind):
    """Find the max numeric value for a spec key across same-kind products."""
    best_val = None
    best_prod = None
    for p in products:
        if p.get("kind") != kind:
            continue
        val = p.get(key)
        if isinstance(val, (int, float)) and not isinstance(val, bool):
            if best_val is None or val > best_val:
                best_val = val
                best_prod = p
    return best_val, best_prod


def _format_value(value, unit, key):
    if value is None or value == "":
        return "—"
    if isinstance(value, bool):
        return "Yes" if value else "No"
    if key == "release_year":
        return str(value)
    if unit == "$":
        return f"${value}"
    if unit:
        return f"{value} {unit}"
    return str(value)


def get_product_details(product_id: str):
    product = get_product(product_id)
    if product is None:
        raise LookupError(f"Product '{product_id}' not found")

    kind = product.get("kind")
    all_items = all_products()
    same_kind = [p for p in all_items if p.get("kind") == kind]

    # Ranking place by TDP / VRAM / cores as a lightweight proxy if not stored
    sorted_by_spec = sorted(
        same_kind,
        key=lambda x: (
            x.get("vram_gb", 0) if kind == "GPU" else x.get("cores", 0),
            x.get("tdp_w", 0)
        ),
        reverse=True
    )
    rank = next((i + 1 for i, p in enumerate(sorted_by_spec) if p["id"] == product_id), None)

    sections_def = GPU_DETAIL_FIELDS if kind == "GPU" else CPU_DETAIL_FIELDS
    sections = []

    for section_title, fields in sections_def:
        rows = []
        for label, key, unit in fields:
            raw_val = product.get(key)
            if key == "rank" and raw_val is None:
                raw_val = rank
            if key == "market_segment" and raw_val is None:
                raw_val = "Desktop"

            display = _format_value(raw_val, unit, key)

            best_text = None
            if isinstance(raw_val, (int, float)) and not isinstance(raw_val, bool) and key not in ("rank", "release_year"):
                # Lower is better for process_nm and tdp_w only if comparing efficiency; keep higher=better except process
                if key == "process_nm":
                    valid = [p.get(key) for p in same_kind if isinstance(p.get(key), (int, float)) and p.get(key) > 0]
                    if valid:
                        best_val = min(valid)
                        best_prod = next((p for p in same_kind if p.get(key) == best_val), None)
                        if best_prod:
                            best_text = f"of {_format_value(best_val, unit, key)} ({best_prod['name']})"
                else:
                    best_val, best_prod = _find_catalog_best(all_items, key, kind)
                    if best_val is not None and best_prod and best_val != raw_val:
                        best_text = f"of {_format_value(best_val, unit, key)} ({best_prod['name']})"

            rows.append({
                "label": label,
                "key": key,
                "value": raw_val,
                "display": display,
                "best_display": best_text,
            })
        sections.append({"title": section_title, "rows": rows})

    # Benchmarks block (Gaming / Synthetic / Compute)
    bench_data = get_benchmarks(product_id)
    benchmark_sections = []
    for cat_key, cat_meta in BENCHMARK_META.items():
        cat_scores = bench_data.get(cat_key, {})
        if not cat_scores:
            continue
        rows = []
        for test_key, score in cat_scores.items():
            label = cat_meta.get("tests", {}).get(test_key, test_key)
            rows.append({
                "label": label,
                "value": score,
                "display": f"{score} {cat_meta.get('unit', '')}".strip(),
            })
        benchmark_sections.append({
            "category": cat_key,
            "title": cat_meta.get("label", cat_key),
            "unit": cat_meta.get("unit", ""),
            "rows": rows,
        })

    return {
        "product": product,
        "rank": rank,
        "sections": sections,
        "benchmarks": benchmark_sections,
    }