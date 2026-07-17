# Import FastAPI
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import Database
from app.database import Base, engine
from app.models.good_return import GoodReturn
from app.models.good_return_item import GoodReturnItem
from app.models.bap import BAP
from app.models.bap_item import BAPItem

# Import Router
from app.routers.good_return import router as good_return_router
from app.routers.bap import router as bap_router

app = FastAPI(
    title="Sistem Form Digital API",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create Tables
Base.metadata.create_all(bind=engine)

# Routers
app.include_router(good_return_router)
app.include_router(bap_router)

# Root Endpoint
@app.get("/")
def root():
    return {
        "message": "Good Return API is running 🚀"
    }