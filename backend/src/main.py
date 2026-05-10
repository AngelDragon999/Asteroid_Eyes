# Import of libraries
from fastapi import FastAPI
from src.routes.near_earth_objects import router
from src.routes.apod import adop_router

app = FastAPI()

app.include_router(router)
app.include_router(adop_router)