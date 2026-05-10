# Import of libraries
from fastapi import FastAPI
from src.routes.near_earth_objects import neo_router
from src.routes.apod import adop_router

app = FastAPI()

app.include_router(neo_router)
app.include_router(adop_router)