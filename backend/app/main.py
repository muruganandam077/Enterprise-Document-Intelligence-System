from fastapi import FastAPI
from app.api.endpoints import router as api_router

app = FastAPI(title="Enterprise Document Intelligence System")

app.include_router(api_router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"message": "Welcome to the Enterprise Document Intelligence System API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
