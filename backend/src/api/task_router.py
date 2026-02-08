from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlmodel import Session, select
from typing import List, Optional
from datetime import datetime
import uuid

from ..models.models import Task
from ..models.schemas import TaskCreate, TaskUpdate, TaskRead
from ..database.database import get_session
from ..services.auth_service import get_current_user_id
from ..services.task_service import TaskService
from ..middleware.auth_middleware import verify_user_owns_resource

router = APIRouter()

@router.get("/", response_model=List[TaskRead])
def get_tasks(
    user_id: str,
    current_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session),
    completed: Optional[bool] = Query(None, description="Filter by completion status"),
    priority: Optional[str] = Query(None, description="Filter by priority"),
    search: Optional[str] = Query(None, description="Search in title/description"),
    tags: Optional[str] = Query(None, description="Filter by tags"),
    due_date_from: Optional[str] = Query(None, description="Filter by due date from (YYYY-MM-DD)"),
    due_date_to: Optional[str] = Query(None, description="Filter by due date to (YYYY-MM-DD)"),
    sort: Optional[str] = Query(None, description="Sort by field (due_date, priority, title, created_at)")
):
    """
    Get all tasks for the specified user.
    The user_id in the path must match the user_id in the JWT token.
    """
    # Verify that the token user_id matches the path user_id
    if current_user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access forbidden: token user_id does not match URL user_id"
        )

    # Get tasks using the service method with all filters
    tasks = TaskService.get_tasks_by_user_id(
        session=session,
        user_id=user_id,
        completed=completed,
        priority=priority,
        search=search,
        tags=tags,
        due_date_from=due_date_from,
        due_date_to=due_date_to,
        sort=sort
    )

    return [TaskRead(
        id=str(task.id),
        user_id=str(task.user_id),
        title=task.title,
        description=task.description,
        completed=task.completed,
        priority=task.priority.value if task.priority else None,
        tags=task.tags,
        due_date=task.due_date,
        recurring_interval=task.recurring_interval.value if task.recurring_interval else None,
        created_at=task.created_at,
        updated_at=task.updated_at
    ) for task in tasks]


@router.post("/", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_task(
    user_id: str,
    task: TaskCreate,
    current_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """
    Create a new task for the specified user.
    The user_id in the path must match the user_id in the JWT token.
    """
    # Verify that the token user_id matches the path user_id
    if current_user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access forbidden: token user_id does not match URL user_id"
        )

    # Create task
    db_task = Task(
        user_id=uuid.UUID(user_id),
        title=task.title,
        description=task.description,
        priority=task.priority,
        tags=task.tags,
        due_date=task.due_date,
        recurring_interval=task.recurring_interval
    )
    session.add(db_task)
    session.commit()
    session.refresh(db_task)

    return TaskRead(
        id=str(db_task.id),
        user_id=str(db_task.user_id),
        title=db_task.title,
        description=db_task.description,
        completed=db_task.completed,
        priority=db_task.priority.value if db_task.priority else None,
        tags=db_task.tags,
        due_date=db_task.due_date,
        recurring_interval=db_task.recurring_interval.value if db_task.recurring_interval else None,
        created_at=db_task.created_at,
        updated_at=db_task.updated_at
    )


@router.get("/{task_id}", response_model=TaskRead)
def get_task(
    user_id: str,
    task_id: str,
    current_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """
    Get a specific task by ID.
    The user_id in the path must match the user_id in the JWT token.
    """
    # Verify that the token user_id matches the path user_id
    if current_user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access forbidden: token user_id does not match URL user_id"
        )

    # Validate UUID format
    try:
        task_uuid = uuid.UUID(task_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid task ID format"
        )

    db_task = session.get(Task, task_uuid)
    if not db_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Verify that the task belongs to the user
    if str(db_task.user_id) != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access forbidden: task does not belong to user"
        )

    return TaskRead(
        id=str(db_task.id),
        user_id=str(db_task.user_id),
        title=db_task.title,
        description=db_task.description,
        completed=db_task.completed,
        priority=db_task.priority.value if db_task.priority else None,
        tags=db_task.tags,
        due_date=db_task.due_date,
        recurring_interval=db_task.recurring_interval.value if db_task.recurring_interval else None,
        created_at=db_task.created_at,
        updated_at=db_task.updated_at
    )


@router.put("/{task_id}", response_model=TaskRead)
def update_task(
    user_id: str,
    task_id: str,
    task_update: TaskUpdate,
    current_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """
    Update a specific task by ID.
    The user_id in the path must match the user_id in the JWT token.
    """
    # Verify that the token user_id matches the path user_id
    if current_user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access forbidden: token user_id does not match URL user_id"
        )

    # Validate UUID format
    try:
        task_uuid = uuid.UUID(task_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid task ID format"
        )

    db_task = session.get(Task, task_uuid)
    if not db_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Verify that the task belongs to the user
    if str(db_task.user_id) != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access forbidden: task does not belong to user"
        )

    # Update task fields
    for field, value in task_update.model_dump(exclude_unset=True).items():
        setattr(db_task, field, value)

    # Update the updated_at timestamp
    db_task.updated_at = datetime.utcnow()

    session.add(db_task)
    session.commit()
    session.refresh(db_task)

    return TaskRead(
        id=str(db_task.id),
        user_id=str(db_task.user_id),
        title=db_task.title,
        description=db_task.description,
        completed=db_task.completed,
        priority=db_task.priority.value if db_task.priority else None,
        tags=db_task.tags,
        due_date=db_task.due_date,
        recurring_interval=db_task.recurring_interval.value if db_task.recurring_interval else None,
        created_at=db_task.created_at,
        updated_at=db_task.updated_at
    )


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    user_id: str,
    task_id: str,
    current_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """
    Delete a specific task by ID.
    The user_id in the path must match the user_id in the JWT token.
    """
    # Verify that the token user_id matches the path user_id
    if current_user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access forbidden: token user_id does not match URL user_id"
        )

    # Validate UUID format
    try:
        task_uuid = uuid.UUID(task_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid task ID format"
        )

    db_task = session.get(Task, task_uuid)
    if not db_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Verify that the task belongs to the user
    if str(db_task.user_id) != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access forbidden: task does not belong to user"
        )

    session.delete(db_task)
    session.commit()


@router.patch("/{task_id}/complete", response_model=TaskRead)
def toggle_task_completion(
    user_id: str,
    task_id: str,
    completed: bool,
    current_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """
    Toggle the completion status of a task.
    The user_id in the path must match the user_id in the JWT token.
    """
    # Verify that the token user_id matches the path user_id
    if current_user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access forbidden: token user_id does not match URL user_id"
        )

    # Validate UUID format
    try:
        task_uuid = uuid.UUID(task_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid task ID format"
        )

    db_task = session.get(Task, task_uuid)
    if not db_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Verify that the task belongs to the user
    if str(db_task.user_id) != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access forbidden: task does not belong to user"
        )

    # Update completion status
    db_task.completed = completed
    db_task.updated_at = datetime.utcnow()

    session.add(db_task)
    session.commit()
    session.refresh(db_task)

    return TaskRead(
        id=str(db_task.id),
        user_id=str(db_task.user_id),
        title=db_task.title,
        description=db_task.description,
        completed=db_task.completed,
        priority=db_task.priority.value if db_task.priority else None,
        tags=db_task.tags,
        due_date=db_task.due_date,
        recurring_interval=db_task.recurring_interval.value if db_task.recurring_interval else None,
        created_at=db_task.created_at,
        updated_at=db_task.updated_at
    )