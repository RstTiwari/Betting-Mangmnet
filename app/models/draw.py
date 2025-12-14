from sqlalchemy import Column, Integer, String, ForeignKey, Date, UniqueConstraint
from sqlalchemy.orm import relationship
from app.database import Base

class Draw(Base):
    __tablename__ = "draws"

    id = Column(Integer, primary_key=True)
    market_id = Column(Integer, ForeignKey("markets.id"), nullable=False)
    draw_date = Column(Date, nullable=False)
    status = Column(String(20), nullable=False)

    market = relationship("Market", back_populates="draws")
    results = relationship("Result", back_populates="draw")
    bets = relationship("Bet", back_populates="draw")

    __table_args__ = (
        UniqueConstraint("market_id", "draw_date", name="uq_market_draw_date"),
    )
