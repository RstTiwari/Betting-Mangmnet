import os
import sys
from fastapi  import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from loguru import logger
from app.routers import items



# Defining the logger configration
logger.add(sys.stderr,format = "{time}/{level}/{message}")
tags_metadata = [
    {
        "name": "misc.",
        "description": "Miscellaneous endpoints that don't fit anywhere else",
    },
    {
        "name": "chats",
        "description": "Used to manage chats",
    },
]

origins = [
    "http://localhost",
    "http://localhost:9123"
]




app = FastAPI(title ="Myfac8ry",versions ="0.0.1",description ="Will answer all your queries",tags_metadata =tags_metadata)
api_app  = FastAPI(title = "Myfac8ry")
api_app.include_router(items.router)
app.mount("/",api_app)





@app.get("/")
def home():
    return {"Hello":"World"}
