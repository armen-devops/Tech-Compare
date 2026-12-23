from data.catalog import HARDWARE_CATALOG, all_products
from core.validator import validate_catalog


def test_catalog_has_products():
    assert all_products()


def test_product_ids_are_unique():
    ids = [p["id"] for p in all_products()]
    assert len(ids) == len(set(ids))


def test_catalog_validation():
    assert validate_catalog(HARDWARE_CATALOG) == []
