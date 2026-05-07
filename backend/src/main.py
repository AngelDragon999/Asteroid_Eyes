# Import of libraries
from fastapi import FastAPI
from src.routes.near_earth_objects import router

app = FastAPI()

app.include_router(router)