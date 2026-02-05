from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import timedelta
from typing import Dict, Any
from passlib.context import CryptContext
import json
import jwt

from sqlmodel import select
from app.database.session import get_async_db
from app.models.user import User as UserModel
from app.schemas.response import Token
from app.auth.jwt import create_access_token, create_refresh_token
from app.auth.dependencies import get_current_user
from app.core.config import settings

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

router = APIRouter()


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against a hashed password."""
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """Hash a plain password."""
    return pwd_context.hash(password)


@router.post("/register", response_model=Dict[str, Any])
async def register_user(
    request: Request,
    db: AsyncSession = Depends(get_async_db)
):
    """
    Register a new user.
    Expects JSON with email, password, and optional name.
    """
    try:
        body = await request.json()
        email = body.get("email")
        password = body.get("password")
        name = body.get("name")

        if not email or not password:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email and password are required"
            )

        # Check if user already exists
        statement = select(UserModel).where(UserModel.email == email)
        result = await db.execute(statement)
        existing_user = result.scalar_one_or_none()

        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="User with this email already exists"
            )

        # Validate password length for bcrypt (max 72 bytes)
        if len(password.encode('utf-8')) > 72:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Password must not exceed 72 bytes"
            )

        # Hash the password
        password_hash = get_password_hash(password)

        # Create new user with password hash
        db_user = UserModel(
            email=email,
            name=name,
            external_id=email,
            password_hash=password_hash  # Add password hash to the user model
        )
        db.add(db_user)
        await db.commit()
        await db.refresh(db_user)

        # Create access and refresh tokens for the new user
        access_token_expires = timedelta(minutes=30)
        refresh_token_expires = timedelta(days=7)

        access_token = create_access_token(
            data={"sub": str(db_user.id), "email": db_user.email, "name": db_user.name or ""},
            expires_delta=access_token_expires
        )

        refresh_token = create_refresh_token(
            data={"sub": str(db_user.id), "email": db_user.email, "name": db_user.name or ""},
            expires_delta=refresh_token_expires
        )

        return {
            "success": True,
            "user": {
                "id": str(db_user.id),
                "email": db_user.email,
                "name": db_user.name,
                "createdAt": db_user.created_at.isoformat() if db_user.created_at else None,
                "updatedAt": db_user.updated_at.isoformat() if db_user.updated_at else None,
                "isActive": True
            },
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer"
        }
    except json.JSONDecodeError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid JSON format"
        )


@router.post("/login", response_model=Dict[str, Any])
async def authenticate_user(
    request: Request,
    db: AsyncSession = Depends(get_async_db)
):
    """
    Authenticate user and return JWT token.
    Expects JSON with email and password.
    """
    try:
        body = await request.json()
        email = body.get("email")
        password = body.get("password")

        if not email or not password:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email and password are required"
            )

        # Validate password length for bcrypt (max 72 bytes)
        if len(password.encode('utf-8')) > 72:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Password must not exceed 72 bytes"
            )

        # Find user by email
        statement = select(UserModel).where(UserModel.email == email)
        result = await db.execute(statement)
        user = result.scalar_one_or_none()

        if not user:
            # To prevent timing attacks, we still run verify_password even if user doesn't exist
            get_password_hash(password)  # Dummy hash to maintain constant time
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid credentials"
            )

        # Verify password
        if not verify_password(password, user.password_hash):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid credentials"
            )

        # Create access and refresh tokens
        access_token_expires = timedelta(minutes=30)
        refresh_token_expires = timedelta(days=7)

        access_token = create_access_token(
            data={"sub": str(user.id), "email": user.email, "name": user.name or ""},
            expires_delta=access_token_expires
        )

        refresh_token = create_refresh_token(
            data={"sub": str(user.id), "email": user.email, "name": user.name or ""},
            expires_delta=refresh_token_expires
        )

        return {
            "success": True,
            "user": {
                "id": str(user.id),
                "email": user.email,
                "name": user.name,
                "createdAt": user.created_at.isoformat() if user.created_at else None,
                "updatedAt": user.updated_at.isoformat() if user.updated_at else None,
                "isActive": True
            },
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer"
        }
    except json.JSONDecodeError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid JSON format"
        )


@router.post("/logout")
async def logout_user():
    """
    Logout user (client-side token removal is sufficient since JWT is stateless).
    """
    return {"success": True}


@router.get("/me", response_model=Dict[str, Any])
async def get_current_user_info(
    current_user: UserModel = Depends(get_current_user)
):
    """
    Get current authenticated user information.
    """
    return {
        "user": {
            "id": str(current_user.id),
            "email": current_user.email,
            "name": current_user.name,
            "createdAt": current_user.created_at.isoformat() if current_user.created_at else None,
            "updatedAt": current_user.updated_at.isoformat() if current_user.updated_at else None,
            "isActive": current_user.is_active
        }
    }


@router.post("/refresh")
async def refresh_access_token(request: Request):
    """
    Refresh JWT access token using a refresh token.
    Expects a refresh token in the request body.
    """
    try:
        body = await request.json()
        refresh_token_str = body.get("refresh_token")

        if not refresh_token_str:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Refresh token is required"
            )

        # Verify the refresh token
        try:
            payload = jwt.decode(
                refresh_token_str,
                settings.jwt_secret_key,
                algorithms=[settings.jwt_algorithm]
            )

            # Check if this is indeed a refresh token (not an access token)
            token_type = payload.get("type")
            if token_type != "refresh":
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Invalid token type: Expected refresh token"
                )

        except jwt.JWTError:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token"
            )

        # Extract user info from the refresh token
        user_id = payload.get("sub")
        user_email = payload.get("email")
        user_name = payload.get("name", "")

        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not refresh token: Missing user ID"
            )

        # Create a new access token
        access_token_expires = timedelta(minutes=settings.access_token_expire_minutes)
        new_access_token = create_access_token(
            data={"sub": user_id, "email": user_email, "name": user_name},
            expires_delta=access_token_expires
        )

        return {
            "access_token": new_access_token,
            "token_type": "bearer",
            "expires_in": settings.access_token_expire_minutes * 60  # seconds
        }

    except json.JSONDecodeError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid JSON format"
        )