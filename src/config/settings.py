from pydantic_settings import BaseSettings
from typing import Dict, Any
from functools import lru_cache

class Settings(BaseSettings):
    """Application settings"""
    # App Configuration
    APP_NAME: str
    DEBUG: bool
    API_V1_STR: str
    
    # AI Models
    GEMINI_API_KEY: str
    GROQ_API_KEY: str
    
    # SERP API Configuration
    SERPAPI_API_KEY: str
    
    # Search Defaults
    DEFAULT_CURRENCY: str = "USD"
    
    @property
    def flight_search_params(self) -> Dict[str, Any]:
        return {
            "engine": "google_flights",
            "api_key": self.SERPAPI_API_KEY,
            "currency": self.DEFAULT_CURRENCY
        }
    
    @property
    def hotel_search_params(self) -> Dict[str, Any]:
        return {
            "engine": "google_hotels",
            "api_key": self.SERPAPI_API_KEY,
            "currency": self.DEFAULT_CURRENCY,
            "sort_by": "rating" # Default sort by rating
        }

    class Config:
        env_file = ".env"

@lru_cache()
def get_settings():
    return Settings()

settings = get_settings()