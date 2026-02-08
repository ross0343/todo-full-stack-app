from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from datetime import timedelta
from typing import Optional

from ..models.models import User, UserCreate, UserRead
from ..services.auth_service import authenticate_user, create_access_token, get_password_hash
from ..database.database import get_session
from ..utils.config import settings

router = APIRouter()

# Define UserCreate and UserRead models for signup/login
from ..models.schemas import UserCreate, UserRead, Token, TokenData

@router.post("/signup", response_model=UserRead)
def signup(user: UserCreate, session: Session = Depends(get_session)):
    """Create a new user account."""
    # Check if user already exists
    existing_user = session.exec(select(User).where(User.email == user.email)).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    # Create new user
    hashed_password = get_password_hash(user.password)
    db_user = User(email=user.email, password_hash=hashed_password)
    session.add(db_user)
    session.commit()
    session.refresh(db_user)

    return UserRead(id=str(db_user.id), email=db_user.email)


@router.post("/signin", response_model=Token)
def signin(user: UserCreate, session: Session = Depends(get_session)):
    """Authenticate user and return access token."""
    db_user = authenticate_user(session, user.email, user.password)
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Create access token
    access_token_expires = timedelta(minutes=settings.access_token_expire_minutes)
    access_token = create_access_token(
        data={"sub": str(db_user.id)}, expires_delta=access_token_expires
    )

    return {"access_token": access_token, "token_type": "bearer"}