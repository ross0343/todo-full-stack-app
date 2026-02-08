# Data Model: Full-Stack Todo Application

**Feature**: 1-fullstack-todo-app
**Date**: 2026-01-01
**Status**: Complete

## Overview

This document defines the data models for the Full-Stack Todo Application, including entities, relationships, validation rules, and state transitions based on the feature specification.

## Entity: User

### Fields
- **id**: UUID (Primary Key)
  - Type: UUID
  - Required: Yes
  - Unique: Yes
  - Description: Unique identifier for the user

- **email**: String
  - Type: String
  - Required: Yes
  - Unique: Yes
  - Validation: Email format
  - Description: User's email address for authentication

- **password_hash**: String
  - Type: String
  - Required: Yes
  - Description: Hashed password using secure algorithm (bcrypt)

- **created_at**: DateTime
  - Type: DateTime
  - Required: Yes
  - Description: Timestamp when user account was created

### Relationships
- **tasks**: One-to-Many relationship with Task entity (one user can have many tasks)

### Validation Rules
- Email must be valid email format
- Email must be unique across all users
- Password must meet security requirements (min 8 chars, complexity)
- Created timestamp automatically set on creation

## Entity: Task

### Fields
- **id**: UUID (Primary Key)
  - Type: UUID
  - Required: Yes
  - Unique: Yes
  - Description: Unique identifier for the task

- **user_id**: UUID (Foreign Key)
  - Type: UUID
  - Required: Yes
  - Foreign Key: References User.id
  - Description: Links task to the user who owns it

- **title**: String
  - Type: String
  - Required: Yes
  - Max Length: 255 characters
  - Description: Brief title/description of the task

- **description**: Text (Optional)
  - Type: Text
  - Required: No
  - Description: Detailed description of the task

- **completed**: Boolean
  - Type: Boolean
  - Required: Yes
  - Default: false
  - Description: Whether the task has been completed

- **priority**: Enum
  - Type: Enum ('high', 'medium', 'low')
  - Required: No
  - Default: 'medium'
  - Description: Priority level of the task

- **tags**: Array of Strings (Optional)
  - Type: Array of Strings
  - Required: No
  - Description: Array of tags/categories for the task

- **due_date**: DateTime (Optional)
  - Type: DateTime
  - Required: No
  - Description: Deadline for completing the task

- **recurring_interval**: String (Optional)
  - Type: String ('daily', 'weekly', 'monthly', 'yearly')
  - Required: No
  - Description: Recurrence pattern for recurring tasks

- **created_at**: DateTime
  - Type: DateTime
  - Required: Yes
  - Description: Timestamp when task was created

- **updated_at**: DateTime
  - Type: DateTime
  - Required: Yes
  - Description: Timestamp when task was last updated

### Relationships
- **user**: Many-to-One relationship with User entity (many tasks belong to one user)

### Validation Rules
- Title must be provided and not empty
- User_id must reference an existing user
- Priority must be one of the allowed values ('high', 'medium', 'low')
- Recurring_interval must be one of the allowed values if provided
- Due_date must be a valid future date if provided
- Tags array cannot exceed 10 tags
- All operations must be filtered by authenticated user_id

### State Transitions
- **New Task**: Created with completed = false
- **Completed**: When PATCH /complete is called with completed = true
- **Reopened**: When PATCH /complete is called with completed = false
- **Recurring Task**: When completed = true and recurring_interval is set, a new task is created with the same properties but future due_date based on interval

## API Contracts

### Authentication Token
- **token**: JWT String
- **expires_at**: DateTime
- **user_id**: UUID
- **claims**: Object containing user information

### Request/Response Objects

#### Task Creation Request
```
{
  "title": "string (required)",
  "description": "string (optional)",
  "priority": "enum (optional)",
  "tags": "array of strings (optional)",
  "due_date": "datetime (optional)",
  "recurring_interval": "string (optional)"
}
```

#### Task Response
```
{
  "id": "uuid",
  "user_id": "uuid",
  "title": "string",
  "description": "string",
  "completed": "boolean",
  "priority": "enum",
  "tags": "array of strings",
  "due_date": "datetime",
  "recurring_interval": "string",
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

## Constraints and Business Rules

1. **User Isolation**: All task operations must be filtered by the authenticated user's ID
2. **Data Integrity**: Foreign key constraints ensure tasks belong to valid users
3. **Recurring Logic**: When a recurring task is completed, a new task is created based on the recurrence interval
4. **Access Control**: Users cannot access or modify tasks belonging to other users
5. **Validation**: All inputs must be validated before database operations
6. **Timestamps**: created_at is set only on creation, updated_at is updated on every modification

## Database Schema

```sql
CREATE TABLE users (
    id UUID PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP NOT NULL
);

CREATE TABLE tasks (
    id UUID PRIMARY KEY,
    user_id UUID NOT NULL REFERENCES users(id),
    title VARCHAR(255) NOT NULL,
    description TEXT,
    completed BOOLEAN NOT NULL DEFAULT FALSE,
    priority VARCHAR(20) CHECK (priority IN ('high', 'medium', 'low')),
    tags TEXT[],
    due_date TIMESTAMP,
    recurring_interval VARCHAR(20) CHECK (recurring_interval IN ('daily', 'weekly', 'monthly', 'yearly')),
    created_at TIMESTAMP NOT NULL,
    updated_at TIMESTAMP NOT NULL
);

CREATE INDEX idx_tasks_user_id ON tasks(user_id);
CREATE INDEX idx_tasks_completed ON tasks(completed);
CREATE INDEX idx_tasks_due_date ON tasks(due_date);
CREATE INDEX idx_tasks_priority ON tasks(priority);
```