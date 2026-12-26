import pytest
from core.benchmarks import compare_benchmarks, get_item_benchmarks, benchmark_categories


def test_categories_have_gaming():
    cats = benchmark_categories()
    assert "gaming" in cats
    assert cats["gaming"]["unit"] == "fps"


def test_compare_requires_two():
    with pytest.raises(ValueError):
        compare_benchmarks(["rtx-5090"])


def test_compare_benchmarks_rows():
    # replace with two ids that exist in your catalog + have seeded data
    result = compare_benchmarks(["rtx-5090", "rx-9070-xt"], "gaming")
    assert result["category"] == "gaming"
    assert len(result["rows"]) > 0
    assert len(result["rows"][0]["values"]) == 2
    