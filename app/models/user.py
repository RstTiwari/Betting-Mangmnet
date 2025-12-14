from sqlalchemy import Column, Integer, String, Numeric, Date
from datetime import datetime
from sqlalchemy.orm import relationship
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True, nullable=False)  # max 50 chars
    password = Column(String(128), nullable=False)  # store hashed password
    balance = Column(Numeric(10, 2), default=0)
    created_at = Column(Date, default=datetime.utcnow)

    bets = relationship("Bet", back_populates="user")

