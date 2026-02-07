"""
Database configuration with PostgreSQL/SQLite support.
Uses PostgreSQL if DATABASE_URL is set, otherwise falls back to SQLite.
"""
import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Load environment variables (optional)
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # python-dotenv not installed, skip

# Default to SQLite for development
DEFAULT_DATABASE_URL = "sqlite:///./blog.db"

# Use PostgreSQL if DATABASE_URL is set, otherwise fallback to SQLite
db_url = os.getenv("DATABASE_URL", "").strip()
SQLALCHEMY_DATABASE_URL = db_url if db_url else DEFAULT_DATABASE_URL

# SQLite requires special connection args
connect_args = {}
if SQLALCHEMY_DATABASE_URL.startswith("sqlite"):
    connect_args = {"check_same_thread": False}

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args=connect_args)


SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()