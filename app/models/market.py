from sqlalchemy import (
    Column, Integer, String, Enum, DateTime,Time, Boolean
)
from sqlalchemy.orm import relationship
from app.database import Base
class Market(Base):
    __tablename__ = "markets"

    id = Column(Integer, primary_key=True)
    name = Column(String(50))
    open_time = Column(Time)
    close_time = Column(Time)
    is_active = Column(Boolean, default=True)

    draws = relationship("Draw", back_populates="market")
