from sqlalchemy import Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from app.database import Base

class Timezone(Base):
    __tablename__ = 'timezones'
    id = Column(Integer, primary_key=True)
    country = Column(String)
    city = Column(String)
    timezone = Column(String)
    utc_offset = Column(String)
    is_dst = Column(Boolean)

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    username = Column(String)
    password = Column(String)