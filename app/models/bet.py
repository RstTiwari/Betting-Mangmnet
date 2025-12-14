from sqlalchemy import Column, Integer, Numeric, Enum, ForeignKey, String,Boolean, Date
from sqlalchemy.orm import relationship
import enum
from app.database import Base
from datetime import datetime

class Bet(Base):
    __tablename__ = "bets"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    draw_id = Column(Integer, ForeignKey("draws.id"))
    digit_type_id = Column(Integer, ForeignKey("digit_types.id"))
    bet_number = Column(String(10), nullable=False)
    amount = Column(Numeric(10, 2))
    is_winner = Column(Boolean, default=False)
    created_at = Column(Date, default=datetime.utcnow)

    user = relationship("User", back_populates="bets")
    draw = relationship("Draw", back_populates="bets")
