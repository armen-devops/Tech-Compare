def rank_products(products, metric):
    valid = [p for p in products if isinstance(p.get(metric), (int, float))]
    return sorted(valid, key=lambda p: p[metric], reverse=True)