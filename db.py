import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import sqlite3

DB_URL = os.environ.get("DATABASE_URL") 
# Create engine using your DB URL
engine = create_engine(DB_URL, echo=True)   # echo=True for SQL logs

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for ORM models
Base = declarative_base()

def get_session():
    """Returns a new DB session."""
    return SessionLocal()
