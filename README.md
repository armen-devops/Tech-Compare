# TechCompare

A Python-powered hardware catalog and comparison web application for CPUs and GPUs from NVIDIA, AMD and Intel.

TechCompare uses nested Python dictionaries as its catalog source. It does not require SQL, SQLite or an external database.

## Features

- CPU and GPU catalog
- Search by model, manufacturer, family or architecture
- Filter by hardware type and manufacturer
- Compare 2–4 products side by side
- REST API powered by FastAPI
- Dictionary catalog validation
- Pytest test suite
- Responsive dark web interface

## Tech stack

- Python 3.10+
- FastAPI
- Uvicorn
- HTML, CSS and JavaScript
- Chart.js (available for future data visualizations)
- Pytest

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/TechCompare.git
cd TechCompare

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
```

On Windows, activate the environment with:

```powershell
.venv\Scripts\Activate.ps1
```

## Run

```bash
uvicorn main:app --reload
```

Open:

- Website: http://127.0.0.1:8000
- API documentation: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

## API examples

```text
GET /api/overview
GET /api/products
GET /api/products?q=ryzen
GET /api/products?kind=GPU&manufacturer=AMD
GET /api/products/rtx-5090
GET /api/filters
GET /api/compare?ids=rtx-5090&ids=rx-9070-xt
GET /api/rank?metric=vram_gb&kind=GPU
```

## Run tests

```bash
pytest -q
```

## Data architecture

All catalog records are Python dictionaries under `data/`. The central catalog in `data/catalog.py` combines the manufacturer-specific dictionaries.

The catalog is in-memory and read-only from the web interface. Changes made while the server is running are not persisted. Edit the Python data files and restart the server to update the catalog.

## Data accuracy

This repository is an extensible starter catalog, not yet an exhaustive specification database. Product specifications should be checked against manufacturer documentation before being used for purchasing decisions. `None` / missing values should be used for unknown specifications rather than guessing.

## Project layout

```text
TechCompare/
├── api/
├── core/
├── data/
├── static/
│   ├── css/
│   └── js/
├── tests/
├── main.py
├── requirements.txt
└── README.md
```

## WARNING

Project is still in alpha version, and need to be fixed, so its too early to install on ur PC/Laptop. Soon will be available