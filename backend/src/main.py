# Import of libraries
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.routes.near_earth_objects import neo_router
from src.routes.apod import adop_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(neo_router)
app.include_router(adop_router)