from sqlmodel import create_engine, Session
from typing import Generator
from sqlmodel import SQLModel  # Import SQLModel to register tables
from ..utils.config import settings

# Create the database engine
engine = create_engine(
    settings.database_url,
    echo=True,  # Set to False in production
    pool_pre_ping=True,  # Verify connections before use
)

def get_session() -> Generator[Session, None, None]:
    """
    Get a database session for dependency injection in FastAPI.
    """
    with Session(engine) as session:
        yield session

def create_db_and_tables():
    """
    Create database tables. Call this function on application startup.
    """
    SQLModel.metadata.create_all(engine)