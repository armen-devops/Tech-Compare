from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from api.routes import router

app = FastAPI(
    title="TechCompare API",
    description="Dictionary-powered CPU and GPU catalog and comparison API.",
    version="1.0.0",
)

app.include_router(router)
app.include_router(router, prefix="/api")

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/", include_in_schema=False)
def home():
    return RedirectResponse(url="/static/index.html")


@app.get("/health", tags=["System"])
def health():
    return {"status": "ok", "service": "TechCompare"}
