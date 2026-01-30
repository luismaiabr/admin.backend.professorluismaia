"""
controllers directory (Routers)

This directory contains the FastAPI Routers.
In the MVC pattern, these act as the **Controllers**.

Responsibilities:
- Receive HTTP requests.
- Validate input data (using Schemas).
- Call the appropriate Service layer functions to handle business logic.
- Return HTTP responses.

Structure:
- `__init__.py`: Aggregates all separate routers into a main `api_router`.
- Individual modules (e.g., `user_controller.py`) define endpoints for specific resources.
"""

from fastapi import APIRouter

# Example of how to structure the aggregator:
# from app.controllers import user_controller

from app.controllers.v1 import register, get_classes

api_router = APIRouter()

api_router.include_router(register.router, prefix="/register", tags=["register"])
api_router.include_router(get_classes.router, tags=["classes"])
