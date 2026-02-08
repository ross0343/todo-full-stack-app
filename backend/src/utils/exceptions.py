from fastapi import HTTPException, status
from typing import Optional


class TodoException(HTTPException):
    """Base exception class for todo application"""
    def __init__(self, detail: str, status_code: int = status.HTTP_400_BAD_REQUEST):
        super().__init__(status_code=status_code, detail=detail)


class UserNotFoundException(TodoException):
    """Raised when a user is not found"""
    def __init__(self, user_id: str):
        super().__init__(
            detail=f"User with id {user_id} not found",
            status_code=status.HTTP_404_NOT_FOUND
        )


class TaskNotFoundException(TodoException):
    """Raised when a task is not found"""
    def __init__(self, task_id: str):
        super().__init__(
            detail=f"Task with id {task_id} not found",
            status_code=status.HTTP_404_NOT_FOUND
        )


class UnauthorizedAccessException(TodoException):
    """Raised when a user tries to access resources they don't own"""
    def __init__(self):
        super().__init__(
            detail="Access forbidden: you don't have permission to access this resource",
            status_code=status.HTTP_403_FORBIDDEN
        )


class DuplicateEmailException(TodoException):
    """Raised when trying to create a user with an email that already exists"""
    def __init__(self):
        super().__init__(
            detail="Email already registered",
            status_code=status.HTTP_409_CONFLICT
        )


class InvalidCredentialsException(TodoException):
    """Raised when invalid credentials are provided during login"""
    def __init__(self):
        super().__init__(
            detail="Incorrect email or password",
            status_code=status.HTTP_401_UNAUTHORIZED
        )