from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import date

class SearchRequest(BaseModel):
    location: str
    check_in_date: str
    check_out_date: str
    guests: int = Field(default=2, ge=1)
    currency: Optional[str] = "USD"

class FlightInfo(BaseModel):
    airline: str
    price: str
    duration: str
    stops: str
    departure: str
    arrival: str
    travel_class: str
    airline_logo: Optional[str]

class HotelInfo(BaseModel):
    name: str
    price: str
    rating: float = Field(ge=0.0, le=5.0)
    location: str
    link: str
    thumbnail: Optional[str]

class SearchResponse(BaseModel):
    flights: List[FlightInfo] = []
    hotels: List[HotelInfo] = []
    ai_recommendation: str = ""
    search_metadata: dict = {}