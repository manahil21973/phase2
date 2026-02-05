from datetime import datetime
from typing import Optional
from fastapi import HTTPException, status
from ..models.user import UserCreate, UserInDB, UserPublic
from ..utils.auth import verify_password, get_password_hash
from uuid import uuid4


class AuthService:
    def __init__(self):
        # In a real application, this would connect to a database
        # For now, we'll use an in-memory store for demonstration
        self.users_db = {}
    
    def create_user(self, user_create: UserCreate) -> UserInDB:
        # Check if user already exists
        if user_create.email in self.users_db:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already registered"
            )
        
        # Create new user
        user_id = str(uuid4())
        password_hash = get_password_hash(user_create.password)
        
        user = UserInDB(
            id=user_id,
            email=user_create.email,
            password_hash=password_hash,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
            is_active=True
        )
        
        self.users_db[user.id] = user
        return user
    
    def authenticate_user(self, email: str, password: str) -> Optional[UserInDB]:
        # Find user by email
        user = None
        for u in self.users_db.values():
            if u.email == email:
                user = u
                break
        
        if not user:
            # To prevent timing attacks, we still run verify_password even if user doesn't exist
            get_password_hash(password)  # Dummy hash to maintain constant time
            return None
        
        if not verify_password(password, user.password_hash):
            return None
        
        return user
    
    def get_user_by_email(self, email: str) -> Optional[UserInDB]:
        for user in self.users_db.values():
            if user.email == email:
                return user
        return None
    
    def get_user_by_id(self, user_id: str) -> Optional[UserInDB]:
        return self.users_db.get(user_id)


# Global instance for now - in a real app, you'd inject this dependency
auth_service = AuthService()
