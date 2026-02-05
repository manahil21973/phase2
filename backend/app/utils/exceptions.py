from typing import Optional
from fastapi import HTTPException, status


class BaseCustomException(Exception):
    """
    Base class for custom exceptions in the application.
    """
    def __init__(self, message: str, error_code: Optional[str] = None):
        self.message = message
        self.error_code = error_code
        super().__init__(self.message)


class TaskNotFoundException(BaseCustomException):
    """
    Raised when a requested task is not found in the database.
    """
    def __init__(self, task_id: str):
        self.task_id = task_id
        super().__init__(
            f"Task with ID {task_id} not found",
            error_code="TASK_NOT_FOUND"
        )


class UserNotFoundException(BaseCustomException):
    """
    Raised when a requested user is not found in the database.
    """
    def __init__(self, user_id: str):
        self.user_id = user_id
        super().__init__(
            f"User with ID {user_id} not found",
            error_code="USER_NOT_FOUND"
        )


class TaskAccessDeniedException(BaseCustomException):
    """
    Raised when a user attempts to access a task that doesn't belong to them.
    """
    def __init__(self, task_id: str, user_id: str):
        self.task_id = task_id
        self.user_id = user_id
        super().__init__(
            f"Access denied: Task with ID {task_id} does not belong to user {user_id}",
            error_code="TASK_ACCESS_DENIED"
        )


class DatabaseOperationException(BaseCustomException):
    """
    Raised when a database operation fails.
    """
    def __init__(self, operation: str, details: Optional[str] = None):
        self.operation = operation
        error_msg = f"Database operation '{operation}' failed"
        if details:
            error_msg += f": {details}"
        super().__init__(error_msg, error_code="DB_OPERATION_FAILED")


class ValidationErrorException(BaseCustomException):
    """
    Raised when validation of input data fails.
    """
    def __init__(self, field: str, reason: str):
        self.field = field
        self.reason = reason
        super().__init__(
            f"Validation error for field '{field}': {reason}",
            error_code="VALIDATION_ERROR"
        )


class DuplicateResourceException(BaseCustomException):
    """
    Raised when attempting to create a resource that already exists.
    """
    def __init__(self, resource_type: str, field: str, value: str):
        self.resource_type = resource_type
        self.field = field
        self.value = value
        super().__init__(
            f"{resource_type} with {field} '{value}' already exists",
            error_code="DUPLICATE_RESOURCE"
        )


# HTTP Exception Utilities
def raise_http_exception(
    status_code: int,
    detail: str,
    headers: Optional[dict] = None
) -> HTTPException:
    """
    Utility function to raise HTTP exceptions with consistent formatting.

    Args:
        status_code: HTTP status code
        detail: Error detail message
        headers: Optional headers to include in the response

    Returns:
        HTTPException: The constructed HTTP exception
    """
    return HTTPException(
        status_code=status_code,
        detail=detail,
        headers=headers
    )


def raise_unauthorized_exception(detail: str = "Not authenticated") -> HTTPException:
    """
    Utility function to raise 401 Unauthorized exceptions.

    Args:
        detail: Error detail message

    Returns:
        HTTPException: 401 Unauthorized exception
    """
    return raise_http_exception(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail=detail
    )


def raise_forbidden_exception(detail: str = "Access forbidden") -> HTTPException:
    """
    Utility function to raise 403 Forbidden exceptions.

    Args:
        detail: Error detail message

    Returns:
        HTTPException: 403 Forbidden exception
    """
    return raise_http_exception(
        status_code=status.HTTP_403_FORBIDDEN,
        detail=detail
    )


def raise_not_found_exception(detail: str = "Resource not found") -> HTTPException:
    """
    Utility function to raise 404 Not Found exceptions.

    Args:
        detail: Error detail message

    Returns:
        HTTPException: 404 Not Found exception
    """
    return raise_http_exception(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=detail
    )


def raise_validation_error_exception(detail: str = "Validation error") -> HTTPException:
    """
    Utility function to raise 400 Bad Request exceptions for validation errors.

    Args:
        detail: Error detail message

    Returns:
        HTTPException: 400 Bad Request exception
    """
    return raise_http_exception(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail=detail
    )