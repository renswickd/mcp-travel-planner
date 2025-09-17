from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    """Application settings"""
    APP_NAME: str = "AI Travel Planner"
    DEBUG: bool = False
    API_V1_STR: str = "/api/v1"
    GEMINI_API_KEY: str
    SERP_API_KEY: str

    class Config:
        env_file = ".env"

@lru_cache()
def get_settings():
    return Settings()

settings = get_settings()