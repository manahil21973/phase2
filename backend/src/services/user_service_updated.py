from datetime import datetime
from typing import Optional
from ..models.user import UserInDB, UserPublic, UserUpdate
from ..utils.auth import verify_password, get_password_hash
from fastapi import HTTPException, status


class UserService:
    def __init__(self, auth_service):
        self.auth_service = auth_service
    
    def get_user_public(self, user: UserInDB) -> UserPublic:
        """Convert UserInDB to UserPublic for safe return"""
        return UserPublic(
            id=user.id,
            email=user.email,
            created_at=user.created_at,
            is_active=user.is_active,
            email_verified=user.email_verified
        )
    
    def update_user(self, user_id: str, user_update: UserUpdate) -> Optional[UserInDB]:
        """Update user information"""
        user = self.auth_service.get_user_by_id(user_id)
        if not user:
            return None
        
        # Update fields if provided
        if user_update.email:
            # Check if new email is already taken by another user
            for u in self.auth_service.users_db.values():
                if u.email == user_update.email and u.id != user_id:
                    raise HTTPException(
                        status_code=status.HTTP_409_CONFLICT,
                        detail="Email already registered"
                    )
            user.email = user_update.email
        
        user.updated_at = datetime.utcnow()
        
        # Update the user in the database
        self.auth_service.users_db[user.id] = user
        return user
    
    def deactivate_user(self, user_id: str) -> bool:
        """Deactivate a user account"""
        user = self.auth_service.get_user_by_id(user_id)
        if not user:
            return False
        
        user.is_active = False
        user.updated_at = datetime.utcnow()
        self.auth_service.users_db[user.id] = user
        return True
    
    def activate_user(self, user_id: str) -> bool:
        """Activate a user account"""
        user = self.auth_service.get_user_by_id(user_id)
        if not user:
            return False
        
        user.is_active = True
        user.updated_at = datetime.utcnow()
        self.auth_service.users_db[user.id] = user
        return True
