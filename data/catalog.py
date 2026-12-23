from .nvidia_gpus import NVIDIA_GPUS
from .amd_gpus import AMD_GPUS
from .intel_gpus import INTEL_GPUS
from .intel_cpus import INTEL_CPUS
from .amd_cpus import AMD_CPUS

# Main data source. This dictionary is intentionally in-memory only.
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


def all_products():
    products = []
    for kind, manufacturers in HARDWARE_CATALOG.items():
        for manufacturer, models in manufacturers.items():
            products.extend(dict(item) for item in models.values())
    return products


def get_product(product_id: str):
    for product in all_products():
        if product["id"] == product_id:
            return product
    return None
