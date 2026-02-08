from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from ..models.models import PriorityEnum, RecurringIntervalEnum
import uuid


class UserCreate(BaseModel):
    email: str
    password: str


class UserRead(BaseModel):
    id: str
    email: str


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    email: Optional[str] = None


class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    priority: Optional[str] = None
    tags: Optional[str] = None
    due_date: Optional[datetime] = None
    recurring_interval: Optional[str] = None


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None
    priority: Optional[str] = None
    tags: Optional[str] = None
    due_date: Optional[datetime] = None
    recurring_interval: Optional[str] = None


class TaskRead(BaseModel):
    id: str
    user_id: str
    title: str
    description: Optional[str] = None
    completed: bool
    priority: Optional[str] = None
    tags: Optional[str] = None
    due_date: Optional[datetime] = None
    recurring_interval: Optional[str] = None
    created_at: datetime
    updated_at: datetime