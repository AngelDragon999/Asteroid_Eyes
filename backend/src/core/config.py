import os
from dotenv import load_dotenv

load_dotenv()

NASA_API_KEY = os.getenv("PRIVATE_API_KEY")

NASA_APIS = {
    "neo": "https://api.nasa.gov/neo/rest/v1/feed",
    "apod": "https://api.nasa.gov/planetary/apod"
}