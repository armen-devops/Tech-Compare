from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse, Response
from fastapi.middleware.gzip import GZipMiddleware
from api.routes import router


app = FastAPI(
    title="TechCompare API",
    description="Dictionary-powered CPU and GPU catalog and comparison API.",
    version="1.0.0",
)

# Compress JSON / HTML / CSS / JS responses over ~500 bytes
app.add_middleware(GZipMiddleware, minimum_size=500)

app.include_router(router)
app.include_router(router, prefix="/api")

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.middleware("http")
async def add_cache_headers(request, call_next):
    response = await call_next(request)
    path = request.url.path
    if path.startswith("/static/"):
        # Static files can be cached aggressively; bump version query if you change files
        response.headers["Cache-Control"] = "public, max-age=86400, stale-while-revalidate=604800"
    elif path.startswith("/api/"):
        # Catalog data is in-memory & read-only -> short edge cache is safe
        if request.method == "GET":
            response.headers["Cache-Control"] = "public, max-age=60"
    return response


@app.get("/favicon.ico")
def favicon():
    return Response(status_code=204)


@app.get("/", include_in_schema=False)
def home():
    return RedirectResponse(url="/static/index.html")


@app.get("/health", tags=["System"])
def health():
    return {"status": "ok", "service": "TechCompare"}