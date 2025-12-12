from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Session
from app.models import Timezone

router = APIRouter()

@router.get("/timezones")
def get_timezones(db: Session = Depends()):
    return db.query(Timezone).all()

@router.get("/timezones/{timezone_str}")
def get_timezone(timezone_str: str, db: Session = Depends()):
    timezone = db.query(Timezone).filter(Timezone.timezone == timezone_str).first()
    if timezone:
        return {
            "time": datetime.now(pytz.timezone(timezone_str)).strftime("%Y-%m-%d %H:%M:%S")
        }
else:
    return {"error": "Timezone not found"}

@router.post("/timezones/convert")
def convert_timezone(timezone_data: dict, db: Session = Depends()):
    source_timezone = timezone_data['source_timezone']
    target_timezone = timezone_data['target_timezone']
    datetime_str = timezone_data['datetime']
    source_tz = pytz.timezone(source_timezone)
    target_tz = pytz.timezone(target_timezone)
    datetime_obj = datetime.strptime(datetime_str, "%Y-%m-%d %H:%M:%S")
    source_tz_datetime = source_tz.localize(datetime_obj)
    target_tz_datetime = source_tz_datetime.astimezone(target_tz)
    return {
        "time": target_tz_datetime.strftime("%Y-%m-%d %H:%M:%S")
    }