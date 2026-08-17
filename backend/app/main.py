from fastapi import FastAPI

from app.routers import health

app = FastAPI(title="CodeLensAI", version="0.1.0")

app.include_router(health.router)
