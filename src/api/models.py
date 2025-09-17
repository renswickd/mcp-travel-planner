from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class FlightRequest(BaseModel):
    origin: str = Field(description="Origin airport code", min_length=3, max_length=3)
    destination: str = Field(description="Destination airport code", min_length=3, max_length=3)
    outbound_date: str
    return_date: str

class HotelRequest(BaseModel):
    location: str = Field(description="Hotel location", min_length=2)
    check_in_date: str
    check_out_date: str

class FlightInfo(BaseModel):
    airline: str
    price: str
    duration: str
    stops: str
    departure: str
    arrival: str
    travel_class: str
    return_date: str
    airline_logo: str

class HotelInfo(BaseModel):
    name: str
    price: str
    rating: float = Field(description="Rating between 0.0 and 5.0", ge=0.0, le=5.0)
    location: str
    link: str

class AIResponse(BaseModel):
    flights: List[FlightInfo] = []
    hotels: List[HotelInfo] = []
    ai_flight_recommendation: str = ""
    ai_hotel_recommendation: str = ""
    itinerary: str = ""

class ItineraryRequest(BaseModel):
    destination: str
    check_in_date: str
    check_out_date: str
    flights: str
    hotels: str