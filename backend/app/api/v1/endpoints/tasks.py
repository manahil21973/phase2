from typing import List, Optional
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import func
from uuid import UUID
from pydantic import BaseModel

from app.database.session import get_async_db
from app.auth.dependencies import get_current_user
from app.models.user import User
from app.models.task import Task as TaskModel, TaskCreate, TaskUpdate, TaskRead
from app.schemas.response import APIResponse, TaskStats
from app.utils.exceptions import (
    raise_not_found_exception,
    raise_forbidden_exception,
    raise_http_exception
)

router = APIRouter()


@router.post("/", response_model=TaskRead)
async def create_task(
    task: TaskCreate,
    db: AsyncSession = Depends(get_async_db),
    current_user: User = Depends(get_current_user)
):
    """
    Create a new task for the current user.
    """
    try:
        # Create task instance with the current user's ID
        db_task = TaskModel(
            **task.dict(),
            user_id=current_user.id
        )

        db.add(db_task)
        await db.commit()
        await db.refresh(db_task)

        return db_task
    except Exception as e:
        await db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Error creating task: {str(e)}"
        )


@router.get("/{task_id}", response_model=TaskRead)
async def read_task(
    task_id: UUID,
    db: AsyncSession = Depends(get_async_db),
    current_user: User = Depends(get_current_user)
):
    """
    Retrieve a specific task by ID.
    """
    statement = select(TaskModel).where(TaskModel.id == task_id)
    result = await db.execute(statement)
    task = result.scalar_one_or_none()

    if not task:
        raise_not_found_exception(f"Task with ID {task_id} not found")

    # Verify that the task belongs to the current user
    if task.user_id != current_user.id:
        raise_forbidden_exception("Access denied: Task does not belong to current user")

    return task


@router.put("/{task_id}", response_model=TaskRead)
async def update_task(
    task_id: UUID,
    task_update: TaskUpdate,
    db: AsyncSession = Depends(get_async_db),
    current_user: User = Depends(get_current_user)
):
    """
    Update a specific task by ID.
    """
    statement = select(TaskModel).where(TaskModel.id == task_id)
    result = await db.execute(statement)
    task = result.scalar_one_or_none()

    if not task:
        raise_not_found_exception(f"Task with ID {task_id} not found")

    # Verify that the task belongs to the current user
    if task.user_id != current_user.id:
        raise_forbidden_exception("Access denied: Task does not belong to current user")

    try:
        # Update task attributes with non-None values
        update_data = task_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(task, field, value)

        await db.commit()
        await db.refresh(task)

        return task
    except Exception as e:
        await db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Error updating task: {str(e)}"
        )


@router.delete("/{task_id}")
async def delete_task(
    task_id: UUID,
    db: AsyncSession = Depends(get_async_db),
    current_user: User = Depends(get_current_user)
):
    """
    Delete a specific task by ID (soft delete).
    """
    statement = select(TaskModel).where(TaskModel.id == task_id)
    result = await db.execute(statement)
    task = result.scalar_one_or_none()

    if not task:
        raise_not_found_exception(f"Task with ID {task_id} not found")

    # Verify that the task belongs to the current user
    if task.user_id != current_user.id:
        raise_forbidden_exception("Access denied: Task does not belong to current user")

    try:
        # Soft delete by setting deleted_at timestamp
        task.deleted_at = func.now()
        await db.commit()

        return {"success": True, "message": "Task deleted successfully"}
    except Exception as e:
        await db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Error deleting task: {str(e)}"
        )


@router.get("/", response_model=List[TaskRead])
async def read_tasks(
    skip: int = 0,
    limit: int = 100,
    completed: Optional[bool] = None,
    search: Optional[str] = None,
    sort_by: Optional[str] = "created_at",
    sort_order: Optional[str] = "desc",
    db: AsyncSession = Depends(get_async_db),
    current_user: User = Depends(get_current_user)
):
    """
    Retrieve all tasks for the current user with optional filtering and sorting.

    Args:
        skip: Number of records to skip for pagination
        limit: Maximum number of records to return
        completed: Filter by completion status (true/false)
        search: Search term to match in title or description
        sort_by: Field to sort by (created_at, updated_at, title, completed)
        sort_order: Sort order (asc or desc)
    """
    from sqlalchemy import asc, desc

    # Build the base query
    statement = select(TaskModel).where(
        TaskModel.user_id == current_user.id,
        TaskModel.deleted_at.is_(None)  # Only non-deleted tasks
    )

    # Apply filters
    if completed is not None:
        statement = statement.where(TaskModel.completed == completed)

    if search:
        statement = statement.where(
            (TaskModel.title.ilike(f"%{search}%")) |
            (TaskModel.description.ilike(f"%{search}%"))
        )

    # Apply sorting
    if sort_by == "created_at":
        order_field = TaskModel.created_at
    elif sort_by == "updated_at":
        order_field = TaskModel.updated_at
    elif sort_by == "title":
        order_field = TaskModel.title
    elif sort_by == "completed":
        order_field = TaskModel.completed
    else:
        order_field = TaskModel.created_at  # default

    if sort_order.lower() == "desc":
        statement = statement.order_by(desc(order_field))
    else:
        statement = statement.order_by(asc(order_field))

    # Apply pagination
    statement = statement.offset(skip).limit(limit)

    result = await db.execute(statement)
    tasks = result.scalars().all()

    return tasks


@router.get("/stats", response_model=TaskStats)
async def get_task_stats(
    db: AsyncSession = Depends(get_async_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get statistics for the current user's tasks.
    """
    from sqlalchemy import func

    # Count total tasks for the user
    total_stmt = select(func.count(TaskModel.id)).where(
        TaskModel.user_id == current_user.id,
        TaskModel.deleted_at.is_(None)
    )

    # Count completed tasks
    completed_stmt = select(func.count(TaskModel.id)).where(
        TaskModel.user_id == current_user.id,
        TaskModel.completed == True,
        TaskModel.deleted_at.is_(None)
    )

    # Execute queries
    total_result = await db.execute(total_stmt)
    total_count = total_result.scalar_one()

    completed_result = await db.execute(completed_stmt)
    completed_count = completed_result.scalar_one()

    # Calculate pending tasks
    pending_count = total_count - completed_count

    # For now, overdue count is 0 (would require due_date field in the future)
    # In a real implementation with due dates, we would count tasks where due_date < current_time and completed == False
    overdue_count = 0

    return TaskStats(
        total_tasks=total_count,
        completed_tasks=completed_count,
        pending_tasks=pending_count,
        overdue_tasks=overdue_count
    )


class BulkUpdateRequest(BaseModel):
    task_ids: List[UUID]
    update_data: TaskUpdate


@router.patch("/bulk-update", response_model=List[TaskRead])
async def bulk_update_tasks(
    bulk_request: BulkUpdateRequest,
    db: AsyncSession = Depends(get_async_db),
    current_user: User = Depends(get_current_user)
):
    """
    Bulk update multiple tasks for the current user.
    """
    from pydantic import BaseModel

    # Verify all tasks belong to the current user
    statement = select(TaskModel).where(
        TaskModel.id.in_(bulk_request.task_ids),
        TaskModel.user_id == current_user.id,
        TaskModel.deleted_at.is_(None)
    )

    result = await db.execute(statement)
    tasks = result.scalars().all()

    # Check if all requested tasks were found
    found_task_ids = {task.id for task in tasks}
    requested_task_ids = set(bulk_request.task_ids)

    if len(found_task_ids) != len(requested_task_ids):
        missing_ids = requested_task_ids - found_task_ids
        raise_not_found_exception(f"One or more tasks not found: {list(missing_ids)}")

    # Update the tasks
    updated_tasks = []
    try:
        for task in tasks:
            update_data = bulk_request.update_data.dict(exclude_unset=True)
            for field, value in update_data.items():
                setattr(task, field, value)

        await db.commit()

        # Refresh all tasks to get updated data
        for task in tasks:
            await db.refresh(task)
            updated_tasks.append(task)

        return updated_tasks
    except Exception as e:
        await db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Error bulk updating tasks: {str(e)}"
        )


@router.patch("/{task_id}/toggle", response_model=TaskRead)
async def toggle_task_completion(
    task_id: UUID,
    db: AsyncSession = Depends(get_async_db),
    current_user: User = Depends(get_current_user)
):
    """
    Toggle the completion status of a specific task by ID.
    """
    statement = select(TaskModel).where(TaskModel.id == task_id)
    result = await db.execute(statement)
    task = result.scalar_one_or_none()

    if not task:
        raise_not_found_exception(f"Task with ID {task_id} not found")

    # Verify that the task belongs to the current user
    if task.user_id != current_user.id:
        raise_forbidden_exception("Access denied: Task does not belong to current user")

    try:
        # Toggle the completion status
        task.completed = not task.completed
        await db.commit()
        await db.refresh(task)

        return task
    except Exception as e:
        await db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Error toggling task completion: {str(e)}"
        )


@router.delete("/bulk-delete")
async def bulk_delete_tasks(
    task_ids: List[UUID],
    db: AsyncSession = Depends(get_async_db),
    current_user: User = Depends(get_current_user)
):
    """
    Bulk delete multiple tasks for the current user (soft delete).
    """
    # Verify all tasks belong to the current user
    statement = select(TaskModel).where(
        TaskModel.id.in_(task_ids),
        TaskModel.user_id == current_user.id,
        TaskModel.deleted_at.is_(None)
    )

    result = await db.execute(statement)
    tasks = result.scalars().all()

    # Check if all requested tasks were found
    found_task_ids = {task.id for task in tasks}
    requested_task_ids = set(task_ids)

    if len(found_task_ids) != len(requested_task_ids):
        missing_ids = requested_task_ids - found_task_ids
        raise_not_found_exception(f"One or more tasks not found: {list(missing_ids)}")

    try:
        # Soft delete all tasks
        for task in tasks:
            task.deleted_at = func.now()

        await db.commit()
        return {"success": True, "message": f"Bulk deleted {len(tasks)} tasks successfully"}
    except Exception as e:
        await db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Error bulk deleting tasks: {str(e)}"
        )