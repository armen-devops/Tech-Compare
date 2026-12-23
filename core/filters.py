from data.catalog import all_products


def catalog_filters():
    products = all_products()
    return {
        "kinds": sorted({p["kind"] for p in products}),
        "manufacturers": sorted({p["manufacturer"] for p in products}),
        "families": sorted({p["family"] for p in products}),
    }
