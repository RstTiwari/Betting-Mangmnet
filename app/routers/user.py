from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.user import UserCreate,UserResponse
from app.models.user import User
from app.utils.hasing import hash_password

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/", response_model=UserResponse)
def create_user(user_data: UserCreate, db: Session = Depends(get_db)):
    user_exist = db.query(User).filter(User.username == user_data.username).first()
    
    if user_exist:
        raise HTTPException(400, "Username already exists")

    hashed_pass = hash_password(user_data.password)

    user = User(
        username=user_data.username,
        password=hashed_pass,
        balance=0
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user
