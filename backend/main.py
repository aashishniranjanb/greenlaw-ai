from fastapi import FastAPI
from backend.api.routes import router

app = FastAPI(
    title="GreenLaw API",
    version="1.0.0",
    description="Production-grade AI system for environmental law enforcement"
)

app.include_router(router)
