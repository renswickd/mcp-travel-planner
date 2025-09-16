from faker import Faker
from datetime import datetime, timedelta
import random

fake = Faker()

class MockDataGenerator:
    """Generate mock travel data"""
    
    @staticmethod
    def generate_flight(origin: str, destination: str, date: str):
        airlines = ["OpenAir", "FreeFlight", "SkyConnect", "AirLink"]
        classes = ["Economy", "Premium Economy", "Business"]
        
        return {
            "airline": random.choice(airlines),
            "flight_number": f"{fake.random_letters(2).upper()}{fake.random_int(100,9999)}",
            "departure": f"{date} {fake.time()}",
            "arrival": f"{date} {fake.time()}",
            "duration": f"{random.randint(1, 8)}h {random.randint(0, 59)}m",
            "price": round(random.uniform(200, 1500), 2),
            "travel_class": random.choice(classes),
            "stops": random.choice(["Non-stop", "1 Stop"])
        }

    @staticmethod
    def generate_hotel(location: str):
        return {
            "name": f"{fake.company()} Hotel",
            "location": f"{location}, {fake.street_address()}",
            "rating": round(random.uniform(3.0, 5.0), 1),
            "price": round(random.uniform(80, 500), 2),
            "amenities": random.sample([
                "WiFi", "Pool", "Spa", "Restaurant", 
                "Fitness Center", "Bar", "Room Service"
            ], k=random.randint(3, 6)),
            "link": f"https://example.com/hotels/{fake.slug()}"
        }