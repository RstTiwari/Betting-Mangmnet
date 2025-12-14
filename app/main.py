import os
import sys
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from loguru import logger
from sqlalchemy.orm import Session
from dotenv import load_dotenv
from .database import Base, engine, SessionLocal
from app.models import user, bet, market, draw, result, digitType
from app.routers import items
from app.routers import user

load_dotenv()

# Create tables if they don't exist
Base.metadata.create_all(bind=engine)


# Logger configuration
logger.add(sys.stderr, format="{time}/{level}/{message}")

# Metadata and origins
tags_metadata = [
    {"name": "misc.", "description": "Miscellaneous endpoints that don't fit anywhere else"},
    {"name": "chats", "description": "Used to manage chats"},
]

origins = [
    "http://localhost",
    "http://localhost:9123",
    "http://localhost:5000"  # Add your custom port here
]

# FastAPI app
app = FastAPI(
    title="Myfac8ry",
    version="0.0.1",
    description="Will answer all your queries",
    openapi_tags=tags_metadata
)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
api_app = FastAPI(title="Myfac8ry API")
api_app.include_router(items.router)
api_app.include_router(user.router)
app.mount("/api", api_app)

# Routes
@app.get("/")
def home():
    return {"Hello": "World"}



# Run app when executing main.py directly
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=5000, reload=True)
