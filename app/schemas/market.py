from pydantic import BaseModel
from datetime import datetime

class MarketCreate(BaseModel):
    name: str
    open_time: datetime
    close_time: datetime

class MarketResponse(BaseModel):
    id: int
    name: str
    status: str

    class Config:
        orm_mode = True
