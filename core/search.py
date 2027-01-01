from data.catalog import all_products

# Pre-normalize searchable fields on the cached products
def _ensure_norm():
    for p in all_products():
        if "_search_blob" not in p:
            p["_search_blob"] = " ".join(
                str(p.get(k, "") or "").casefold()
                for k in ("name", "family", "architecture", "manufacturer")
            )


_ensure_norm()


def search_products(query="", kind=None, manufacturer=None, family=None):
    query = (query or "").strip().casefold()
    results = all_products()

    if kind and kind.upper() in {"CPU", "GPU"}:
        k = kind.upper()
        results = [p for p in results if p["kind"] == k]
    if manufacturer:
        m = manufacturer.casefold()
        results = [p for p in results if p["manufacturer"].casefold() == m]
    if family:
        f = family.casefold()
        results = [p for p in results if p["family"].casefold() == f]
    if query:
        results = [p for p in results if query in p.get("_search_blob", "")]

    return sorted(results, key=lambda p: (p["manufacturer"], p["name"]))