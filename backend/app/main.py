from fastapi import FastAPI

app = FastAPI(
    title="DriveGuard API",
    description="Intelligent Vehicle Authorization and Immobilization System",
    version="1.0.0"
)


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