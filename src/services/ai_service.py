from langchain_google_genai import ChatGoogleGenerativeAI
from ..config.settings import settings
import asyncio
from typing import Dict, Any
from functools import lru_cache

@lru_cache(maxsize=1)
def initialize_llm():
    """Initialize and cache the LLM instance."""
    return ChatGoogleGenerativeAI(
        model="gemini-pro",
        google_api_key=settings.GEMINI_API_KEY,
        temperature=0.7
    )

async def get_ai_recommendation(data_type: str, formatted_data: str) -> str:
    """Get AI recommendations for flights or hotels."""
    llm = initialize_llm()
    
    # Configure prompt based on data type
    prompts = {
        "flights": """Analyze these flight options and recommend the best one:
                     Consider: price, duration, stops, and comfort.
                     Format your response with emojis and markdown.""",
        "hotels": """Analyze these hotel options and recommend the best one:
                    Consider: price, rating, location, and amenities.
                    Format your response with emojis and markdown."""
    }

    try:
        response = await asyncio.to_thread(
            llm.invoke,
            f"{prompts[data_type]}\n\nData:\n{formatted_data}"
        )
        return response.content
    except Exception as e:
        raise Exception(f"AI recommendation error: {str(e)}")