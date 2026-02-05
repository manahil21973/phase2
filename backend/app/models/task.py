from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from typing import Optional
import uuid
from .user import User


class TaskBase(SQLModel):
    title: str = Field(min_length=1, max_length=255, nullable=False)
    description: Optional[str] = Field(max_length=1000)
    completed: bool = Field(default=False)


class Task(TaskBase, table=True):
    """
    Task model representing a user's todo item with properties:
    id, title (required, max 255 chars), description (optional, max 1000 chars),
    completed (boolean, default false), created_at (timestamp), updated_at (timestamp),
    deleted_at (timestamp, nullable), user_id (foreign key to User)
    """
    id: Optional[uuid.UUID] = Field(default_factory=uuid.uuid4, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)
    updated_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)
    deleted_at: Optional[datetime] = Field(default=None)

    # Foreign key to User
    user_id: uuid.UUID = Field(foreign_key="user.id", nullable=False)

    # Relationship to User
    user: Optional[User] = Relationship(back_populates="tasks")



class TaskRead(TaskBase):
    """Schema for reading task data"""
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]
    user_id: uuid.UUID


class TaskCreate(TaskBase):
    """Schema for creating a new task"""
    pass


class TaskUpdate(SQLModel):
    """Schema for updating task data"""
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None


class TaskPublic(TaskBase):
    """Public schema for task data without sensitive information"""
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime
    user_id: uuid.UUID