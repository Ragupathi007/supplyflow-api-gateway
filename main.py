from fastapi import FastAPI

app = FastAPI(
    title="Supply Chain Platform API",
    description="Enterprise Supply Chain and Inventory Management Platform",
    version="1.0.0",
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to Supply Chain Platform",
        "status": "running",
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "api-gateway",
    }