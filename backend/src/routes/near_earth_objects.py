from fastapi import APIRouter, Depends
import requests
from src.services.nasa_services import get_asteroids
from src.core.config import NASA_API_KEY, BASE_URL

router = APIRouter(prefix="/neo", tags=["NEO"])

def get_fetcher():
    return requests.get

@router.get("/")
def fetch_neo(start_date: str, end_date: str, fetcher = Depends(get_fetcher)):
    params = {
        "start_date": start_date,
        "end_date": end_date,
        "api_key": NASA_API_KEY
    }

    data = get_asteroids(fetcher, BASE_URL, params)
    return data