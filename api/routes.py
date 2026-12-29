from fastapi import APIRouter, HTTPException, Query
from core.comparator import compare_products
from core.details import get_product_details
from core.filters import catalog_filters
from core.ranking import rank_products
from core.search import search_products
from data.catalog import all_products, get_product
from data.games import all_games, compare_game

router = APIRouter()


@router.get("/overview")
def overview():
    products = all_products()
    counts = {
        "total": len(products),
        "gpus": sum(p["kind"] == "GPU" for p in products),
        "cpus": sum(p["kind"] == "CPU" for p in products),
        "manufacturers": sorted({p["manufacturer"] for p in products}),
    }
    return counts


@router.get("/products")
def products(
    q: str = "",
    kind: str | None = None,
    manufacturer: str | None = None,
    family: str | None = None,
):
    results = search_products(q, kind, manufacturer, family)
    return {"count": len(results), "items": results}


@router.get("/products/{product_id}")
def product_details(product_id: str):
    product = get_product(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.get("/filters")
def filters():
    return catalog_filters()


@router.get("/compare")
def compare(ids: list[str] = Query(..., description="Repeat ids, e.g. ?ids=rtx-5090&ids=rx-9070-xt")):
    try:
        return compare_products(ids)
    except (ValueError, LookupError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("/rank")
def ranking(metric: str = "vram_gb", kind: str | None = None):
    items = search_products(kind=kind)
    return {"metric": metric, "items": rank_products(items, metric)}


from core.benchmarks import (
    benchmark_categories,
    get_item_benchmarks,
    compare_benchmarks,
    gaming_scores,
)


@router.get("/benchmarks/categories")
def benchmarks_categories():
    return benchmark_categories()


@router.get("/benchmarks/gaming")
def benchmarks_gaming(ids: list[str] | None = Query(None)):
    return {"items": gaming_scores(ids)}


@router.get("/compare/benchmarks")
def compare_benchmarks_route(
    ids: list[str] = Query(..., description="Repeat ids, e.g. ?ids=rtx-5090&ids=rx-9070-xt"),
    category: str | None = None,
):
    try:
        return compare_benchmarks(ids, category)
    except (ValueError, LookupError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("/benchmarks/{product_id}")
def product_benchmarks(product_id: str):
    try:
        return get_item_benchmarks(product_id)
    except LookupError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.get("/products/{product_id}/details")
def product_details_full(product_id: str):
    try:
        return get_product_details(product_id)
    except LookupError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.get("/games")
def games_list():
    return {"games": all_games()}


@router.get("/compare/game")
def compare_by_game(
    ids: list[str] = Query(..., description="Repeat ids, e.g. ?ids=rtx-5090&ids=rx-9070-xt"),
    game: str = Query(..., description="Game id from /games"),
):
    try:
        return compare_game(ids, game)
    except (ValueError, LookupError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc