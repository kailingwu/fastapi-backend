from fastapi import FastAPI

app = FastAPI(title="FastAPI Backend", version="0.1.0")


@app.get("/health", tags=["system"])
async def health_check() -> dict[str, str]:
    """Return a simple liveness response."""
    return {"status": "ok"}
