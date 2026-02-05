from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Dict, Optional
from .jwt import verify_token, decode_token_for_user_id
from ..models.user import User
from ..database.session import get_async_db
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession
from ..core.config import settings

# Get the actual settings object (settings is already an instance)
current_settings = settings


# HTTP Bearer token authentication scheme
security = HTTPBearer(
    scheme_name="JWT",
    description="Enter JWT token in the format: Bearer &lt;token&gt;"
)


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_async_db)
) -> User:
    """
    Dependency to get the current user from the JWT token.

    This function verifies the JWT token and retrieves the corresponding user from the database.

    Args:
        credentials: HTTP authorization credentials containing the JWT token
        db: Async database session for querying user

    Returns:
        User: The authenticated user object

    Raises:
        HTTPException: If the token is invalid or user doesn't exist
    """
    token = credentials.credentials

    try:
        # Decode the token to get the user ID
        user_id = decode_token_for_user_id(token)

        # Query the database for the user
        statement = select(User).where(User.id == user_id)
        result = await db.execute(statement)
        user = result.scalar_one_or_none()

        if user is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found"
            )

        return user

    except HTTPException:
        # Re-raise HTTP exceptions (they're already formatted properly)
        raise
    except Exception as e:
        # Handle any other exceptions during token verification
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Could not validate credentials: {str(e)}"
        )


def get_current_user_id(
    credentials: HTTPAuthorizationCredentials = Depends(security)
) -> str:
    """
    Dependency to get the current user ID from the JWT token.

    This function verifies the JWT token and extracts the user ID without querying the database.

    Args:
        credentials: HTTP authorization credentials containing the JWT token

    Returns:
        str: The authenticated user ID

    Raises:
        HTTPException: If the token is invalid
    """
    token = credentials.credentials
    return decode_token_for_user_id(token)


def verify_user_owns_resource(
    user_id: str = Depends(get_current_user_id),
    resource_user_id: str = None
) -> bool:
    """
    Verify that the current user owns a specific resource.

    Args:
        user_id: The ID of the currently authenticated user
        resource_user_id: The ID of the user who owns the resource being accessed

    Returns:
        bool: True if the user owns the resource, raises HTTPException otherwise

    Raises:
        HTTPException: If the user doesn't own the resource (403 Forbidden)
    """
    if resource_user_id is None:
        # If no resource owner is specified, assume access is allowed
        return True

    if user_id != resource_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: You don't have permission to access this resource"
        )

    return True


# Alias for convenience
get_current_active_user = get_current_user