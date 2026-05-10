# Astronomy Picture of the Day

from fastapi import APIRouter, Depends
import requests
from src.services.apod_services import get_apod
from src.core.config import NASA_API_KEY, NASA_APIS

adop_router = APIRouter(prefix="/apod", tags=["APOD"])

def get_fetcher():
    return requests.get

@adop_router.get("/")
def fetch_apod(date: str, fetcher = Depends(get_fetcher)):
    params = {
        "date": date,
        "api_key": NASA_API_KEY
    }

    image_of_day = get_apod(fetcher, NASA_APIS["apod"], params)
    return image_of_day