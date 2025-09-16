from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    """Application settings"""
    APP_NAME: str = "Travel Planner"
    DEBUG: bool = True
    API_V1_STR: str = "/api/v1"
    
    # Mock Data Settings
    MOCK_FLIGHTS_COUNT: int = 6
    MOCK_HOTELS_COUNT: int = 9
    
    class Config:
        env_file = ".env"

@lru_cache()
def get_settings():
    return Settings()

settings = get_settings()