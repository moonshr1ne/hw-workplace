from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(
    title="Catalog Service",
    version="0.1.0",
    description="Minimal service for SOA homework. No business logic."
)

@app.get("/health", tags=["health"])
def health():
    return JSONResponse(status_code=200, content={"status": "ok"})

@app.get("/", tags=["meta"])
def root():
    return {
        "service": "catalog-service",
        "health": "/health"
    }
