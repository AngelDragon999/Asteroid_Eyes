from fastapi import APIRouter, Depends
import requests
from src.services.nasa_services import get_asteroids
from src.core.config import NASA_API_KEY, NASA_APIS

neo_router = APIRouter(prefix="/neo", tags=["NEO"])

def get_fetcher():
    return requests.get

@neo_router.get("/")
def fetch_neo(start_date: str, end_date: str, fetcher = Depends(get_fetcher)):
    params = {
        "start_date": start_date,
        "end_date": end_date,
        "api_key": NASA_API_KEY
    }

    data = get_asteroids(fetcher, NASA_APIS["neo"], params)
    return data