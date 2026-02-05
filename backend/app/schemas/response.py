from typing import Optional, Generic, TypeVar
from pydantic import BaseModel
from typing import TypeVar


DataT = TypeVar('DataT')


class APIResponse(BaseModel, Generic[DataT]):
    success: bool
    data: Optional[DataT] = None
    message: Optional[str] = None


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    user_id: str


class TaskStats(BaseModel):
    total_tasks: int
    completed_tasks: int
    pending_tasks: int
    overdue_tasks: int  # Assuming we have due dates in the future