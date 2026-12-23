from core.search import search_products


def test_search_by_name():
    results = search_products("5090")
    assert any(p["id"] == "rtx-5090" for p in results)


def test_filter_by_kind():
    results = search_products(kind="CPU")
    assert results
    assert all(p["kind"] == "CPU" for p in results)


def test_filter_by_manufacturer():
    results = search_products(manufacturer="AMD")
    assert results
    assert all(p["manufacturer"] == "AMD" for p in results)
