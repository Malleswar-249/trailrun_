from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Session
from app.models import User

router = APIRouter()

@router.post("/users")
def create_user(user_data: dict, db: Session = Depends()):
    new_user = User(username=user_data['username'], password=user_data['password'])
    db.add(new_user)
    db.commit()
    return {"message": "User created successfully"}

@router.post("/login")
def login_user(user_data: dict, db: Session = Depends()):
    user = db.query(User).filter(User.username == user_data['username']).first()
    if user and user.password == user_data['password']:
        return {"token": "your_token_here"}
else:
    return {"error": "Invalid username or password"}