from sqlalchemy import create_engine, Column, Integer, String, Boolean, Float, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import datetime
import os
from dotenv import load_dotenv

load_dotenv()

# Database URL from environment or default to local sqlite for development
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./test.db")

Base = declarative_base()
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class ClothingItem(Base):
    __tablename__ = "clothing_items"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    category = Column(String) # Top, Bottom, Shoes, etc.
    color = Column(String)
    material = Column(String)
    style = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class DiagnosisHistory(Base):
    __tablename__ = "diagnosis_history"
    
    id = Column(Integer, primary_key=True, index=True)
    item1_id = Column(Integer)
    item2_id = Column(Integer)
    occasion = Column(String)
    is_match = Column(Boolean)
    match_score = Column(Float)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

# Note: In a real app, you'd use Alembic for migrations.
# This is a simplified setup for the demo.
