from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix ="/items",tags=["items"])

@router.get("/")
def getItems():
    return {"items":["apple","mango"]}


@router.put("/{itemId}")
def updateItem(itemId:int):
    return {"itemId":itemId}
