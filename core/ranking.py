def rank_products(products, metric):
    # Ranking is only available for a numeric field present on the products.
    valid = [p for p in products if isinstance(p.get(metric), (int, float))]
    return sorted(valid, key=lambda p: p[metric], reverse=True)
