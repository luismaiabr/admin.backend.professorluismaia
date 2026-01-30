"""
config.py

This module handles the application configuration settings.
It uses Pydantic Settings to load environment variables from the .env file.
This ensures that all configuration is centralized and validated.

Usage:
    from app.core.config import settings
    print(settings.SUPABASE_URL)
"""

from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List

class Settings(BaseSettings):
    PROJECT_NAME: str = "Back.v0.ProfessorLuisMaia"
    API_V1_STR: str = "/api/v1"
    
    # CORS Settings
    # In production, this should be parsed from a comma-separated string or list
    BACKEND_CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:8000"]

    # Configuration for loading .env file
    model_config = SettingsConfigDict(
        env_file=".env",
        env_ignore_empty=True,
        extra="ignore"
    )

settings = Settings()
