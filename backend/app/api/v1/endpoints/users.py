from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID

from app.database.session import get_async_db
from app.auth.dependencies import get_current_user
from app.models.user import User as UserModel, UserRead, UserUpdate
from app.utils.exceptions import raise_not_found_exception, raise_forbidden_exception

router = APIRouter()


@router.get("/me", response_model=UserRead)
async def read_users_me(current_user: UserModel = Depends(get_current_user)):
    """
    Retrieve the current user's profile.
    """
    return current_user


@router.get("/{user_id}", response_model=UserRead)
async def read_user(
    user_id: UUID,
    db: AsyncSession = Depends(get_async_db),
    current_user: UserModel = Depends(get_current_user)
):
    """
    Retrieve a specific user by ID.
    """
    from sqlmodel import select

    statement = select(UserModel).where(UserModel.id == user_id)
    result = await db.execute(statement)
    user = result.scalar_one_or_none()

    if not user:
        raise_not_found_exception(f"User with ID {user_id} not found")

    # Verify that the current user is requesting their own data
    if user.id != current_user.id:
        raise_forbidden_exception("Access denied: Cannot access other user's data")

    return user


@router.put("/me", response_model=UserRead)
async def update_user(
    user_update: UserUpdate,
    db: AsyncSession = Depends(get_async_db),
    current_user: UserModel = Depends(get_current_user)
):
    """
    Update the current user's profile.
    """
    try:
        # Update user attributes with non-None values
        update_data = user_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(current_user, field, value)

        await db.commit()
        await db.refresh(current_user)

        return current_user
    except Exception as e:
        await db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Error updating user: {str(e)}"
        )


@router.delete("/me")
async def delete_user(
    db: AsyncSession = Depends(get_async_db),
    current_user: UserModel = Depends(get_current_user)
):
    """
    Delete the current user account.
    """
    try:
        # In a real implementation, you might want to soft-delete or deactivate the user
        # For now, we'll remove the user from the database
        db.delete(current_user)
        await db.commit()

        return {"success": True, "message": "User account deleted successfully"}
    except Exception as e:
        await db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Error deleting user: {str(e)}"
        )