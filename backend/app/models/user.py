from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from typing import Optional, List
import uuid


class UserBase(SQLModel):
    external_id: str = Field(unique=True, index=True, nullable=False)
    email: str = Field(unique=True, index=True, nullable=False)
    name: Optional[str] = Field(default=None)
    is_active: bool = Field(default=True)


class User(UserBase, table=True):
    """
    User model representing an authenticated user with unique identifier that owns tasks.
    Attributes include id, authentication details.
    """
    id: Optional[uuid.UUID] = Field(default_factory=uuid.uuid4, primary_key=True)
    password_hash: str = Field(nullable=False)  # Add password hash field
    created_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)
    updated_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)

    # Relationship to tasks - using string reference to avoid circular import
    tasks: List["Task"] = Relationship(back_populates="user", sa_relationship_kwargs={"lazy": "select"})



class UserRead(UserBase):
    """Schema for reading user data"""
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime


class UserCreate(UserBase):
    """Schema for creating a new user"""
    password: str  # Plain password for creation


class UserUpdate(SQLModel):
    """Schema for updating user data"""
    external_id: Optional[str] = None
    email: Optional[str] = None
    name: Optional[str] = None
    is_active: Optional[bool] = None
    password_hash: Optional[str] = None