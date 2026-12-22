from fastapi import FastAPI

from app.models import User, DriverProfile
from app.api.auth import router as auth_router


app = FastAPI(
    title="DriveGuard API",
    description="Intelligent Vehicle Authorization and Immobilization System",
    version="1.0.0"
)


app.include_router(auth_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to DriveGuard API",
        "status": "Running",
        "project": "DriveGuard"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }