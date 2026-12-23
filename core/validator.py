REQUIRED_FIELDS = {"id", "name", "manufacturer", "kind", "family", "architecture", "release_year"}


def validate_catalog(catalog):
    errors = []
    seen_ids = set()
    for kind, manufacturers in catalog.items():
        for manufacturer, models in manufacturers.items():
            for key, product in models.items():
                missing = REQUIRED_FIELDS - product.keys()
                if missing:
                    errors.append(f"{key}: missing fields {sorted(missing)}")
                if product.get("id") in seen_ids:
                    errors.append(f"{key}: duplicate product id {product.get('id')}")
                seen_ids.add(product.get("id"))
                if product.get("kind") != kind:
                    errors.append(f"{key}: kind does not match catalog group {kind}")
                if product.get("manufacturer") != manufacturer:
                    errors.append(f"{key}: manufacturer does not match catalog group {manufacturer}")
    return errors
