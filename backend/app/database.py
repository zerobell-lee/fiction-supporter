from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .base import Base

# SQLite database for MVP development
SQLALCHEMY_DATABASE_URL = "sqlite:///fiction_supporter.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, 
    connect_args={"check_same_thread": False}  # Needed for SQLite
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create tables
def create_tables():
    # Import models here to avoid circular imports
    from . import models
    Base.metadata.create_all(bind=engine)

# Dependency to get database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()