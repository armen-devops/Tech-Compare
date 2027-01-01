from .nvidia_gpus import NVIDIA_GPUS
from .amd_gpus import AMD_GPUS
from .intel_gpus import INTEL_GPUS
from .intel_cpus import INTEL_CPUS
from .amd_cpus import AMD_CPUS

HARDWARE_CATALOG = {
    "GPU": {
        "NVIDIA": NVIDIA_GPUS,
        "AMD": AMD_GPUS,
        "Intel": INTEL_GPUS,
    },
    "CPU": {
        "Intel": INTEL_CPUS,
        "AMD": AMD_CPUS,
    },
}

# Pre-build flat list and id -> product index once at import time.
# Data is in-memory and immutable, so no need to rebuild on every request.
_PRODUCTS = []
_BY_ID = {}

for _kind, _manufacturers in HARDWARE_CATALOG.items():
    for _manufacturer, _models in _manufacturers.items():
        for _item in _models.values():
            _p = dict(_item)
            _PRODUCTS.append(_p)
            _BY_ID[_p["id"]] = _p


def all_products():
    """Return a shallow copy of the cached product list (fast)."""
    return list(_PRODUCTS)


def get_product(product_id: str):
    """O(1) lookup by product id."""
    return _BY_ID.get(product_id)