from sqlalchemy import Column, Integer, Enum, String, DateTime, ForeignKey,Time,UniqueConstraint
from sqlalchemy.orm import relationship
from app.database import Base

class Result(Base):
    __tablename__ = "results"

    id = Column(Integer, primary_key=True)
    draw_id = Column(Integer, ForeignKey("draws.id"))
    digit_type_id = Column(Integer, ForeignKey("digit_types.id"))
    winning_number = Column(String(4), nullable=False)
    draw = relationship("Draw", back_populates="results")

    __table_args__ = (
        UniqueConstraint("draw_id", "digit_type_id"),
    )

