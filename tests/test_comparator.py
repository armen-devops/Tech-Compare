import pytest
from core.comparator import compare_products


def test_compare_two_gpus():
    result = compare_products(["rtx-5090", "rx-9070-xt"])
    assert result["kind"] == "GPU"
    assert len(result["products"]) == 2
    assert result["rows"]


def test_reject_mixed_cpu_gpu():
    with pytest.raises(ValueError):
        compare_products(["rtx-5090", "ryzen-7-9800x3d"])


def test_requires_two_products():
    with pytest.raises(ValueError):
        compare_products(["rtx-5090"])
