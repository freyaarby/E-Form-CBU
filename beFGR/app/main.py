from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine

# Import model agar SQLAlchemy membuat tabel
from app.models.good_return import GoodReturn
from app.models.good_return_item import GoodReturnItem

# Import router
from app.routers.good_return import router as good_return_router

app = FastAPI(
    title="Good Return API",
    version="1.0.0"
)

# =========================
# CORS
# =========================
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

# =========================
# Create Tables
# =========================
Base.metadata.create_all(bind=engine)

# =========================
# Routers
# =========================
app.include_router(good_return_router)

# =========================
# Root Endpoint
# =========================
@app.get("/")
def root():
    return {
        "message": "Good Return API is running 🚀"
    }