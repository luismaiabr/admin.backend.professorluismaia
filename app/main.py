"""
main.py

This is the entry point of the FastAPI application.
It initializes the FastAPI app instance, configures Middleware (like CORS),
and includes the API routers (controllers).

Functionality:
- App Initialization: Creates the `app` object.
- Middleware: Sets up Cross-Origin Resource Sharing (CORS) to allow requests from the frontend.
- Routing: Mounts the main API router layout.
- Health Check: Provides a basic root endpoint to verify the server is running.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
# from app.controllers import api_router  # Placeholder for when controllers are created

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# Set all CORS enabled origins
if settings.BACKEND_CORS_ORIGINS:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.BACKEND_CORS_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
#add routers to fastapi
from app.controllers.v1.register import router as register_router

# ...

app.include_router(register_router, prefix=settings.API_V1_STR)
@app.get("/")
def read_root():
    """
    Root endpoint for health check.
    Returns:
        dict: A welcome message indicating the service is online.
    """
    return {"message": "Welcome to the Professor Luis Maia Backend", "docs_url": "/docs"}

# Include Routers
# app.include_router(api_router, prefix=settings.API_V1_STR)
