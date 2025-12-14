from pydantic import BaseModel

class PlaceBet(BaseModel):
    market_id: int
    bet_type: str
    number: str
    amount: float

class BetResponse(BaseModel):
    id: int
    bet_type: str
    number: str
    amount: float
    status: str

    class Config:
        orm_mode = True
