import os
from dotenv import load_dotenv

# Load environment variables first
load_dotenv()

def create_app():
    # Import here to ensure environment is loaded first
    from fastapi import FastAPI
    from fastapi.middleware.cors import CORSMiddleware
    from app.core.config import settings
    from app.api.v1.api import api_router

    app = FastAPI(
        title=settings.project_name,
        version=settings.version,
        description="Todo API with authentication and task management",
        openapi_url=f"{settings.api_v1_prefix}/openapi.json"
    )

    # Set up CORS middleware
    if settings.allowed_origins == '*':
        allow_origins_list = ["*"]
    else:
        # Split the allowed_origins string by comma to allow multiple origins
        allow_origins_list = [origin.strip() for origin in settings.allowed_origins.split(',')]

    app.add_middleware(
        CORSMiddleware,
        allow_origins=allow_origins_list,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Include API routes
    app.include_router(api_router, prefix=settings.api_v1_prefix)

    @app.get("/")
    def read_root():
        return {
            "message": "Welcome to the Todo API",
            "version": settings.version,
            "docs": "/docs",
            "redoc": "/redoc"
        }

    @app.get("/health")
    def health_check():
        return {"status": "healthy", "version": settings.version, "api": "todo-api"}

    return app


app = create_app()