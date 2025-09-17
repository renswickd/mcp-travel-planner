from fastapi import APIRouter, HTTPException
from typing import Optional
from .models import *
from ..services.flight_service import FlightService
from ..services.hotel_service import HotelService
from ..services.ai_service import get_ai_recommendation

router = APIRouter()
flight_service = FlightService()
hotel_service = HotelService()

@router.post("/search_flights/", response_model=AIResponse)
async def search_flights(request: FlightRequest):
    try:
        flights = await flight_service.search_flights(request)
        if not flights:
            raise HTTPException(status_code=404, detail="No flights found")
            
        recommendation = await get_ai_recommendation("flights", str(flights))
        return AIResponse(
            flights=flights,
            ai_flight_recommendation=recommendation
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/search_hotels/", response_model=AIResponse)
async def search_hotels(request: HotelRequest):
    try:
        hotels = await hotel_service.search_hotels(request)
        if not hotels:
            raise HTTPException(status_code=404, detail="No hotels found")
            
        recommendation = await get_ai_recommendation("hotels", str(hotels))
        return AIResponse(
            hotels=hotels,
            ai_hotel_recommendation=recommendation
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))