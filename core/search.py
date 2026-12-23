from data.catalog import all_products


def search_products(query="", kind=None, manufacturer=None, family=None):
    query = (query or "").strip().casefold()
    results = all_products()

    if kind and kind.upper() in {"CPU", "GPU"}:
        results = [p for p in results if p["kind"] == kind.upper()]
    if manufacturer:
        results = [p for p in results if p["manufacturer"].casefold() == manufacturer.casefold()]
    if family:
        results = [p for p in results if p["family"].casefold() == family.casefold()]
    if query:
        results = [
            p for p in results
            if query in p["name"].casefold()
            or query in p["family"].casefold()
            or query in p["architecture"].casefold()
            or query in p["manufacturer"].casefold()
        ]
    return sorted(results, key=lambda p: (p["manufacturer"], p["name"]))
