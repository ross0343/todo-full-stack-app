from sqlmodel import Session, select
from typing import List, Optional
from datetime import datetime
import uuid

from ..models.models import Task, User
from ..models.schemas import TaskCreate, TaskUpdate
from ..utils.exceptions import TaskNotFoundException, UnauthorizedAccessException
from ..utils.logging import app_logger


class TaskService:
    """
    Service class for handling task-related operations.
    """

    @staticmethod
    def get_tasks_by_user_id(session: Session, user_id: str,
                           completed: Optional[bool] = None,
                           priority: Optional[str] = None,
                           search: Optional[str] = None,
                           tags: Optional[str] = None,
                           due_date_from: Optional[str] = None,
                           due_date_to: Optional[str] = None,
                           sort: Optional[str] = None) -> List[Task]:
        """
        Get all tasks for a specific user with optional filters.
        """
        # Validate user_id format
        try:
            user_uuid = uuid.UUID(user_id)
        except ValueError:
            raise ValueError(f"Invalid user ID format: {user_id}")

        query = select(Task).where(Task.user_id == user_uuid)

        # Apply filters
        if completed is not None:
            query = query.where(Task.completed == completed)
        if priority is not None:
            query = query.where(Task.priority == priority)
        if search:
            query = query.where(Task.title.contains(search) |
                              (Task.description.contains(search) if Task.description else False))
        if tags:
            # Filter by tags (case-insensitive partial match)
            query = query.where(Task.tags.contains(tags))
        if due_date_from:
            # Filter by due date from
            from datetime import datetime
            date_from = datetime.strptime(due_date_from, '%Y-%m-%d')
            query = query.where(Task.due_date >= date_from)
        if due_date_to:
            # Filter by due date to
            from datetime import datetime
            date_to = datetime.strptime(due_date_to, '%Y-%m-%d')
            query = query.where(Task.due_date <= date_to)

        # Apply sorting
        if sort == "due_date":
            query = query.order_by(Task.due_date)
        elif sort == "priority":
            query = query.order_by(Task.priority)
        elif sort == "title":
            query = query.order_by(Task.title)
        elif sort == "created_at":
            query = query.order_by(Task.created_at)

        tasks = session.exec(query).all()
        app_logger.info(f"Retrieved {len(tasks)} tasks for user {user_id}")
        return tasks

    @staticmethod
    def create_task(session: Session, user_id: str, task_data: TaskCreate) -> Task:
        """
        Create a new task for a specific user.
        """
        # Validate user_id format
        try:
            user_uuid = uuid.UUID(user_id)
        except ValueError:
            raise ValueError(f"Invalid user ID format: {user_id}")

        # Create task
        db_task = Task(
            user_id=user_uuid,
            title=task_data.title,
            description=task_data.description,
            priority=task_data.priority,
            tags=task_data.tags,
            due_date=task_data.due_date,
            recurring_interval=task_data.recurring_interval
        )

        session.add(db_task)
        session.commit()
        session.refresh(db_task)

        app_logger.info(f"Created task {db_task.id} for user {user_id}")
        return db_task

    @staticmethod
    def get_task_by_id(session: Session, task_id: str, user_id: str) -> Task:
        """
        Get a specific task by ID for a specific user.
        """
        # Validate UUID formats
        try:
            task_uuid = uuid.UUID(task_id)
            user_uuid = uuid.UUID(user_id)
        except ValueError:
            raise ValueError(f"Invalid task ID or user ID format")

        db_task = session.get(Task, task_uuid)
        if not db_task:
            raise TaskNotFoundException(task_id)

        # Verify that the task belongs to the user
        if str(db_task.user_id) != user_id:
            raise UnauthorizedAccessException()

        app_logger.info(f"Retrieved task {task_id} for user {user_id}")
        return db_task

    @staticmethod
    def update_task(session: Session, task_id: str, user_id: str, task_data: TaskUpdate) -> Task:
        """
        Update a specific task by ID for a specific user.
        """
        # Validate UUID formats
        try:
            task_uuid = uuid.UUID(task_id)
            user_uuid = uuid.UUID(user_id)
        except ValueError:
            raise ValueError(f"Invalid task ID or user ID format")

        db_task = session.get(Task, task_uuid)
        if not db_task:
            raise TaskNotFoundException(task_id)

        # Verify that the task belongs to the user
        if str(db_task.user_id) != user_id:
            raise UnauthorizedAccessException()

        # Update task fields
        for field, value in task_data.model_dump(exclude_unset=True).items():
            setattr(db_task, field, value)

        # Update the updated_at timestamp
        db_task.updated_at = datetime.utcnow()

        session.add(db_task)
        session.commit()
        session.refresh(db_task)

        app_logger.info(f"Updated task {task_id} for user {user_id}")
        return db_task

    @staticmethod
    def delete_task(session: Session, task_id: str, user_id: str) -> None:
        """
        Delete a specific task by ID for a specific user.
        """
        # Validate UUID formats
        try:
            task_uuid = uuid.UUID(task_id)
            user_uuid = uuid.UUID(user_id)
        except ValueError:
            raise ValueError(f"Invalid task ID or user ID format")

        db_task = session.get(Task, task_uuid)
        if not db_task:
            raise TaskNotFoundException(task_id)

        # Verify that the task belongs to the user
        if str(db_task.user_id) != user_id:
            raise UnauthorizedAccessException()

        session.delete(db_task)
        session.commit()

        app_logger.info(f"Deleted task {task_id} for user {user_id}")

    @staticmethod
    def toggle_task_completion(session: Session, task_id: str, user_id: str, completed: bool) -> Task:
        """
        Toggle the completion status of a task.
        """
        # Validate UUID formats
        try:
            task_uuid = uuid.UUID(task_id)
            user_uuid = uuid.UUID(user_id)
        except ValueError:
            raise ValueError(f"Invalid task ID or user ID format")

        db_task = session.get(Task, task_uuid)
        if not db_task:
            raise TaskNotFoundException(task_id)

        # Verify that the task belongs to the user
        if str(db_task.user_id) != user_id:
            raise UnauthorizedAccessException()

        # Update completion status
        db_task.completed = completed
        db_task.updated_at = datetime.utcnow()

        session.add(db_task)
        session.commit()
        session.refresh(db_task)

        app_logger.info(f"Toggled completion status for task {task_id} for user {user_id}")
        return db_task

    @staticmethod
    def create_recurring_task(session: Session, original_task: Task) -> Optional[Task]:
        """
        Create a new task instance based on a recurring task's settings.
        """
        if not original_task.recurring_interval:
            return None

        # Calculate next due date based on interval
        next_due_date = None
        if original_task.due_date:
            import datetime as dt
            if original_task.recurring_interval == "daily":
                next_due_date = original_task.due_date + dt.timedelta(days=1)
            elif original_task.recurring_interval == "weekly":
                next_due_date = original_task.due_date + dt.timedelta(weeks=1)
            elif original_task.recurring_interval == "monthly":
                # Simple monthly calculation (add 30 days)
                next_due_date = original_task.due_date + dt.timedelta(days=30)
            elif original_task.recurring_interval == "yearly":
                # Simple yearly calculation (add 365 days)
                next_due_date = original_task.due_date + dt.timedelta(days=365)

        # Create new task with same properties but different due date
        new_task = Task(
            user_id=original_task.user_id,
            title=original_task.title,
            description=original_task.description,
            priority=original_task.priority,
            tags=original_task.tags,
            due_date=next_due_date,
            recurring_interval=original_task.recurring_interval
        )

        session.add(new_task)
        session.commit()
        session.refresh(new_task)

        app_logger.info(f"Created recurring task instance {new_task.id} based on {original_task.id}")
        return new_task