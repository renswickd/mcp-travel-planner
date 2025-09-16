from pydantic import BaseModel
from typing import List, Optional
from datetime import date

class FlightRequest(BaseModel):
    origin: str
    destination: str
    outbound_date: date
    return_date: date

class HotelRequest(BaseModel):
    location: str
    check_in_date: date
    check_out_date: date

class CompleteSearchRequest(BaseModel):
    flight_request: FlightRequest
    hotel_request: HotelRequest

class Flight(BaseModel):
    airline: str
    flight_number: str
    departure: str
    arrival: str
    duration: str
    price: float
    travel_class: str
    stops: str

class Hotel(BaseModel):
    name: str
    location: str
    rating: float
    price: float
    amenities: List[str]
    link: str