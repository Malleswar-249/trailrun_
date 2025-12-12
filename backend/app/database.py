from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from app.config import Settings

engine = create_engine(Settings().DATABASE_URL)
Session = sessionmaker(bind=engine)
Base = declarative_base()