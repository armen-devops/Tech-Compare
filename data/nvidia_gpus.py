# Values are included only where they are reasonably established.
# None means not yet verified/entered; it does not mean zero.
NVIDIA_GPUS = {
    "rtx-5090": {
        "id": "rtx-5090", "name": "GeForce RTX 5090", "manufacturer": "NVIDIA",
        "kind": "GPU", "family": "RTX 50", "architecture": "Blackwell",
        "release_year": 2025, "vram_gb": 32, "memory_type": "GDDR7",
        "memory_bus_bits": 512, "tdp_w": 575, "interface": "PCIe 5.0 x16",
        "ray_tracing": True, "upscaling": "DLSS 4",
        "description": "Enthusiast desktop graphics card."
    },
    "rtx-5080": {
        "id": "rtx-5080", "name": "GeForce RTX 5080", "manufacturer": "NVIDIA",
        "kind": "GPU", "family": "RTX 50", "architecture": "Blackwell",
        "release_year": 2025, "vram_gb": 16, "memory_type": "GDDR7",
        "memory_bus_bits": 256, "tdp_w": 360, "interface": "PCIe 5.0 x16",
        "ray_tracing": True, "upscaling": "DLSS 4",
        "description": "High-end desktop graphics card."
    },
    "rtx-5070-ti": {"id":"rtx-5070-ti","name":"GeForce RTX 5070 Ti","manufacturer":"NVIDIA","kind":"GPU","family":"RTX 50","architecture":"Blackwell","release_year":2025,"vram_gb":16,"memory_type":"GDDR7","memory_bus_bits":256,"tdp_w":300,"interface":"PCIe 5.0","ray_tracing":True,"upscaling":"DLSS 4","description":""},
    "rtx-5070": {"id":"rtx-5070","name":"GeForce RTX 5070","manufacturer":"NVIDIA","kind":"GPU","family":"RTX 50","architecture":"Blackwell","release_year":2025,"vram_gb":12,"memory_type":"GDDR7","memory_bus_bits":192,"tdp_w":250,"interface":"PCIe 5.0","ray_tracing":True,"upscaling":"DLSS 4","description":""},
    "rtx-5060-ti": {"id":"rtx-5060-ti","name":"GeForce RTX 5060 Ti","manufacturer":"NVIDIA","kind":"GPU","family":"RTX 50","architecture":"Blackwell","release_year":2025,"vram_gb":16,"memory_type":"GDDR7","memory_bus_bits":128,"tdp_w":180,"interface":"PCIe 5.0","ray_tracing":True,"upscaling":"DLSS 4","description":""},
    "rtx-5060": {"id":"rtx-5060","name":"GeForce RTX 5060","manufacturer":"NVIDIA","kind":"GPU","family":"RTX 50","architecture":"Blackwell","release_year":2025,"vram_gb":8,"memory_type":"GDDR7","memory_bus_bits":128,"tdp_w":145,"interface":"PCIe 5.0","ray_tracing":True,"upscaling":"DLSS 4","description":""},
    "rtx-5050": {"id":"rtx-5050","name":"GeForce RTX 5050","manufacturer":"NVIDIA","kind":"GPU","family":"RTX 50","architecture":"Blackwell","release_year":2025,"vram_gb":8,"memory_type":"GDDR6","memory_bus_bits":128,"tdp_w":130,"interface":"PCIe 5.0","ray_tracing":True,"upscaling":"DLSS 4","description":""},
    "rtx-4090": {"id":"rtx-4090","name":"GeForce RTX 4090","manufacturer":"NVIDIA","kind":"GPU","family":"RTX 40","architecture":"Ada Lovelace","release_year":2022,"vram_gb":24,"memory_type":"GDDR6X","memory_bus_bits":384,"tdp_w":450,"interface":"PCIe 4.0 x16","ray_tracing":True,"upscaling":"DLSS 3","description":""},
    "rtx-4080-super": {"id":"rtx-4080-super","name":"GeForce RTX 4080 SUPER","manufacturer":"NVIDIA","kind":"GPU","family":"RTX 40","architecture":"Ada Lovelace","release_year":2024,"vram_gb":16,"memory_type":"GDDR6X","memory_bus_bits":256,"tdp_w":320,"interface":"PCIe 4.0 x16","ray_tracing":True,"upscaling":"DLSS 3","description":""},
    "rtx-4080": {"id":"rtx-4080","name":"GeForce RTX 4080","manufacturer":"NVIDIA","kind":"GPU","family":"RTX 40","architecture":"Ada Lovelace","release_year":2022,"vram_gb":16,"memory_type":"GDDR6X","memory_bus_bits":256,"tdp_w":320,"interface":"PCIe 4.0 x16","ray_tracing":True,"upscaling":"DLSS 3","description":""},
    "rtx-4070-ti-super": {"id":"rtx-4070-ti-super","name":"GeForce RTX 4070 Ti SUPER","manufacturer":"NVIDIA","kind":"GPU","family":"RTX 40","architecture":"Ada Lovelace","release_year":2024,"vram_gb":16,"memory_type":"GDDR6X","memory_bus_bits":256,"tdp_w":285,"interface":"PCIe 4.0","ray_tracing":True,"upscaling":"DLSS 3","description":""},
    "rtx-4070": {"id":"rtx-4070","name":"GeForce RTX 4070","manufacturer":"NVIDIA","kind":"GPU","family":"RTX 40","architecture":"Ada Lovelace","release_year":2023,"vram_gb":12,"memory_type":"GDDR6X","memory_bus_bits":192,"tdp_w":200,"interface":"PCIe 4.0","ray_tracing":True,"upscaling":"DLSS 3","description":""},
    "rtx-4060-ti": {"id":"rtx-4060-ti","name":"GeForce RTX 4060 Ti","manufacturer":"NVIDIA","kind":"GPU","family":"RTX 40","architecture":"Ada Lovelace","release_year":2023,"vram_gb":8,"memory_type":"GDDR6","memory_bus_bits":128,"tdp_w":160,"interface":"PCIe 4.0","ray_tracing":True,"upscaling":"DLSS 3","description":""},
    "rtx-4060": {"id":"rtx-4060","name":"GeForce RTX 4060","manufacturer":"NVIDIA","kind":"GPU","family":"RTX 40","architecture":"Ada Lovelace","release_year":2023,"vram_gb":8,"memory_type":"GDDR6","memory_bus_bits":128,"tdp_w":115,"interface":"PCIe 4.0","ray_tracing":True,"upscaling":"DLSS 3","description":""},
    "rtx-3090": {"id":"rtx-3090","name":"GeForce RTX 3090","manufacturer":"NVIDIA","kind":"GPU","family":"RTX 30","architecture":"Ampere","release_year":2020,"vram_gb":24,"memory_type":"GDDR6X","memory_bus_bits":384,"tdp_w":350,"interface":"PCIe 4.0","ray_tracing":True,"upscaling":"DLSS 2","description":""},
    "rtx-3080": {"id":"rtx-3080","name":"GeForce RTX 3080","manufacturer":"NVIDIA","kind":"GPU","family":"RTX 30","architecture":"Ampere","release_year":2020,"vram_gb":10,"memory_type":"GDDR6X","memory_bus_bits":320,"tdp_w":320,"interface":"PCIe 4.0","ray_tracing":True,"upscaling":"DLSS 2","description":""},
    "rtx-3070": {"id":"rtx-3070","name":"GeForce RTX 3070","manufacturer":"NVIDIA","kind":"GPU","family":"RTX 30","architecture":"Ampere","release_year":2020,"vram_gb":8,"memory_type":"GDDR6","memory_bus_bits":256,"tdp_w":220,"interface":"PCIe 4.0","ray_tracing":True,"upscaling":"DLSS 2","description":""},
    "rtx-3060": {"id":"rtx-3060","name":"GeForce RTX 3060","manufacturer":"NVIDIA","kind":"GPU","family":"RTX 30","architecture":"Ampere","release_year":2021,"vram_gb":12,"memory_type":"GDDR6","memory_bus_bits":192,"tdp_w":170,"interface":"PCIe 4.0","ray_tracing":True,"upscaling":"DLSS 2","description":""},
    "rtx-2080-ti": {"id":"rtx-2080-ti","name":"GeForce RTX 2080 Ti","manufacturer":"NVIDIA","kind":"GPU","family":"RTX 20","architecture":"Turing","release_year":2018,"vram_gb":11,"memory_type":"GDDR6","memory_bus_bits":352,"tdp_w":250,"interface":"PCIe 3.0","ray_tracing":True,"upscaling":"DLSS 2","description":""},
    "gtx-1080-ti": {"id":"gtx-1080-ti","name":"GeForce GTX 1080 Ti","manufacturer":"NVIDIA","kind":"GPU","family":"GTX 10","architecture":"Pascal","release_year":2017,"vram_gb":11,"memory_type":"GDDR5X","memory_bus_bits":352,"tdp_w":250,"interface":"PCIe 3.0","ray_tracing":False,"upscaling":None,"description":""},
    "gtx-1660-super": {"id":"gtx-1660-super","name":"GeForce GTX 1660 SUPER","manufacturer":"NVIDIA","kind":"GPU","family":"GTX 16","architecture":"Turing","release_year":2019,"vram_gb":6,"memory_type":"GDDR6","memory_bus_bits":192,"tdp_w":125,"interface":"PCIe 3.0","ray_tracing":False,"upscaling":None,"description":""},
    "gt-1030": {"id":"gt-1030","name":"GeForce GT 1030","manufacturer":"NVIDIA","kind":"GPU","family":"GT","architecture":"Pascal","release_year":2017,"vram_gb":2,"memory_type":"GDDR5","memory_bus_bits":64,"tdp_w":30,"interface":"PCIe 3.0","ray_tracing":False,"upscaling":None,"description":""},
    "titan-rtx": {"id":"titan-rtx","name":"TITAN RTX","manufacturer":"NVIDIA","kind":"GPU","family":"Titan","architecture":"Turing","release_year":2018,"vram_gb":24,"memory_type":"GDDR6","memory_bus_bits":384,"tdp_w":280,"interface":"PCIe 3.0","ray_tracing":True,"upscaling":"DLSS","description":""},
}
