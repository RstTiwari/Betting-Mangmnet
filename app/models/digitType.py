from sqlalchemy import Column, Integer, String, Boolean, Numeric
from sqlalchemy.orm import relationship
from app.database import Base
class DigitType(Base):
    __tablename__ = "digit_types"

    id = Column(Integer, primary_key=True)
    name = Column(String(10), unique=True, nullable=False)  
    digits = Column(Integer)
