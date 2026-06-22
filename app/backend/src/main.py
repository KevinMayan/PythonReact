from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.core.config import settings
from src.api.v1.routers import fruit_router, health_router

# Application Object

app = FastAPI(title=settings.APP_NAME, docs_url="/api/v1/docs")

# Config CORS Middleware 

app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ALLOW_ORIGINS,
        allow_credentials=settings.CORS_ALLOW_CREDENTIALS,
        allow_methods=settings.CORS_ALLOW_METHODS,
        allow_headers=settings.CORS_ALLOW_HEADERS,
)

# Include Routers
app.include_router(fruit_router.router)
app.include_router(health_router.router)
