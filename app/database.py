from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
import os
load_dotenv()



# Create SQLAlchemy engine
engine = create_engine(os.getenv("DATABASE_URL"))

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
# DB session dependency
def get_db():
    db = SessionLocal()
    try:
        print("db connected")
        yield db
    finally:
        db.close()
