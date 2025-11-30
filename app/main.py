from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.routers import health, sweater
from app.utils.logger import get_logger

logger = get_logger(__name__)

app = FastAPI(
    title="Christmas Sweater TryOn Backend",
    version="0.1.0",
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_allow_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(sweater.router)


@app.get("/")
async def root():
    return {"message": "Christmas Sweater TryOn Backend is running."}
