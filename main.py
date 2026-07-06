import os
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title = "BOYO")

class HotelInfo(BaseModel):
    name: str
    rooms_available: int
    cost_per_night: str

@app.get("/api/hotel", response_model=HotelInfo)
def get_hotel():

    return HotelInfo(
        name=os.getenv("HOTEL_NAME", "Oyo Default Stay"),
        rooms_available=int(os.getenv("ROOMS_AVAILABLE", "0")),
        cost_per_night=os.getenv("COST_PER_NIGHT", "₹0")
    )