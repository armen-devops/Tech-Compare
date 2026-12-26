from data.catalog import get_product
from core.benchmarks import compare_benchmarks

GPU_FIELDS = [
    ("Architecture", "architecture"),
    ("Series / family", "family"),
    ("Release year", "release_year"),
    ("VRAM", "vram_gb", "GB"),
    ("Memory type", "memory_type"),
    ("Memory bus", "memory_bus_bits", "bit"),
    ("Board power", "tdp_w", "W"),
    ("Interface", "interface"),
    ("Ray tracing", "ray_tracing"),
    ("Upscaling", "upscaling"),
]

CPU_FIELDS = [
    ("Architecture", "architecture"),
    ("Series / family", "family"),
    ("Release year", "release_year"),
    ("Cores", "cores"),
    ("Threads", "threads"),
    ("Base clock", "base_clock_ghz", "GHz"),
    ("Boost clock", "boost_clock_ghz", "GHz"),
    ("Socket", "socket"),
    ("TDP", "tdp_w", "W"),
    ("Cache", "cache_mb", "MB"),
    ("Integrated graphics", "integrated_graphics"),
]


def compare_products(product_ids):
    if not product_ids or len(product_ids) < 2:
        raise ValueError("Select at least two products to compare.")
    if len(product_ids) > 4:
        raise ValueError("You can compare up to four products at once.")

    products = [get_product(pid) for pid in product_ids]
    if any(product is None for product in products):
        raise LookupError("One or more product IDs were not found.")
    if len({p["kind"] for p in products}) != 1:
        raise ValueError("CPU and GPU products cannot be compared in the same comparison.")

    fields = GPU_FIELDS if products[0]["kind"] == "GPU" else CPU_FIELDS
    rows = []
    for label, key, *unit in fields:
        values = []
        for product in products:
            value = product.get(key)
            if value is None:
                formatted = "Not specified"
            elif isinstance(value, bool):
                formatted = "Yes" if value else "No"
            else:
                formatted = f"{value} {unit[0]}" if unit else str(value)
            values.append({"product_id": product["id"], "value": value, "display": formatted})
        rows.append({"label": label, "key": key, "values": values})

    return {"kind": products[0]["kind"], "products": products, "rows": rows}

if __name__ == "__main__":
    compare_benchmarks(["rtx-5090", "rx-9070-xt"], "gaming")