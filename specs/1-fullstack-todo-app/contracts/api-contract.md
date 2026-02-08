# API Contract: Full-Stack Todo Application

**Feature**: 1-fullstack-todo-app
**Date**: 2026-01-01
**Status**: Complete

## Overview

This document defines the API contracts for the Full-Stack Todo Application. All endpoints require JWT authentication in the Authorization header (Bearer token) and enforce user isolation through the {user_id} path parameter.

## Authentication

All protected endpoints require:
- Header: `Authorization: Bearer <JWT_TOKEN>`
- Path parameter: `{user_id}` must match the user_id in the JWT token
- Returns 401 Unauthorized if token is invalid or expired

## API Endpoints

### Task Management

#### GET /api/{user_id}/tasks
**Description**: Retrieve all tasks for the specified user

**Parameters**:
- `user_id` (path): UUID of the authenticated user (must match JWT)
- `filter` (query, optional): Filter by status ('completed', 'incomplete')
- `priority` (query, optional): Filter by priority ('high', 'medium', 'low')
- `search` (query, optional): Search in title/description
- `sort` (query, optional): Sort by ('due_date', 'priority', 'title', 'created_at')

**Headers**:
- `Authorization: Bearer <JWT_TOKEN>`

**Response**:
- 200: Array of Task objects
- 401: Unauthorized
- 403: Forbidden (user_id mismatch)

**Example Response**:
```json
[
  {
    "id": "uuid-string",
    "user_id": "uuid-string",
    "title": "Task title",
    "description": "Task description",
    "completed": false,
    "priority": "medium",
    "tags": ["tag1", "tag2"],
    "due_date": "2023-12-31T10:00:00Z",
    "recurring_interval": "weekly",
    "created_at": "2023-12-01T10:00:00Z",
    "updated_at": "2023-12-01T10:00:00Z"
  }
]
```

#### POST /api/{user_id}/tasks
**Description**: Create a new task for the specified user

**Parameters**:
- `user_id` (path): UUID of the authenticated user (must match JWT)

**Headers**:
- `Authorization: Bearer <JWT_TOKEN>`

**Request Body**:
```json
{
  "title": "string (required)",
  "description": "string (optional)",
  "priority": "enum ('high', 'medium', 'low') (optional)",
  "tags": "array of strings (optional)",
  "due_date": "datetime (optional)",
  "recurring_interval": "string ('daily', 'weekly', 'monthly', 'yearly') (optional)"
}
```

**Response**:
- 201: Created Task object
- 400: Bad request (validation error)
- 401: Unauthorized
- 403: Forbidden (user_id mismatch)

**Example Response**:
```json
{
  "id": "uuid-string",
  "user_id": "uuid-string",
  "title": "New task",
  "description": "Task description",
  "completed": false,
  "priority": "medium",
  "tags": ["work"],
  "due_date": "2023-12-31T10:00:00Z",
  "recurring_interval": null,
  "created_at": "2023-12-01T10:00:00Z",
  "updated_at": "2023-12-01T10:00:00Z"
}
```

#### GET /api/{user_id}/tasks/{id}
**Description**: Retrieve a specific task for the specified user

**Parameters**:
- `user_id` (path): UUID of the authenticated user (must match JWT)
- `id` (path): UUID of the task to retrieve

**Headers**:
- `Authorization: Bearer <JWT_TOKEN>`

**Response**:
- 200: Task object
- 401: Unauthorized
- 403: Forbidden (user_id mismatch or task not owned by user)
- 404: Task not found

**Example Response**:
```json
{
  "id": "uuid-string",
  "user_id": "uuid-string",
  "title": "Task title",
  "description": "Task description",
  "completed": false,
  "priority": "medium",
  "tags": ["tag1", "tag2"],
  "due_date": "2023-12-31T10:00:00Z",
  "recurring_interval": "weekly",
  "created_at": "2023-12-01T10:00:00Z",
  "updated_at": "2023-12-01T10:00:00Z"
}
```

#### PUT /api/{user_id}/tasks/{id}
**Description**: Update a specific task for the specified user

**Parameters**:
- `user_id` (path): UUID of the authenticated user (must match JWT)
- `id` (path): UUID of the task to update

**Headers**:
- `Authorization: Bearer <JWT_TOKEN>`

**Request Body**:
```json
{
  "title": "string (optional)",
  "description": "string (optional)",
  "priority": "enum ('high', 'medium', 'low') (optional)",
  "tags": "array of strings (optional)",
  "due_date": "datetime (optional)",
  "recurring_interval": "string ('daily', 'weekly', 'monthly', 'yearly') (optional)"
}
```

**Response**:
- 200: Updated Task object
- 400: Bad request (validation error)
- 401: Unauthorized
- 403: Forbidden (user_id mismatch or task not owned by user)
- 404: Task not found

**Example Response**:
```json
{
  "id": "uuid-string",
  "user_id": "uuid-string",
  "title": "Updated task title",
  "description": "Updated description",
  "completed": false,
  "priority": "high",
  "tags": ["work", "urgent"],
  "due_date": "2023-12-31T10:00:00Z",
  "recurring_interval": "weekly",
  "created_at": "2023-12-01T10:00:00Z",
  "updated_at": "2023-12-01T11:00:00Z"
}
```

#### DELETE /api/{user_id}/tasks/{id}
**Description**: Delete a specific task for the specified user

**Parameters**:
- `user_id` (path): UUID of the authenticated user (must match JWT)
- `id` (path): UUID of the task to delete

**Headers**:
- `Authorization: Bearer <JWT_TOKEN>`

**Response**:
- 204: No Content
- 401: Unauthorized
- 403: Forbidden (user_id mismatch or task not owned by user)
- 404: Task not found

#### PATCH /api/{user_id}/tasks/{id}/complete
**Description**: Toggle the completion status of a task and handle recurring tasks

**Parameters**:
- `user_id` (path): UUID of the authenticated user (must match JWT)
- `id` (path): UUID of the task to update

**Headers**:
- `Authorization: Bearer <JWT_TOKEN>`

**Request Body**:
```json
{
  "completed": "boolean (required)"
}
```

**Response**:
- 200: Updated Task object (and potentially new recurring task if applicable)
- 400: Bad request (validation error)
- 401: Unauthorized
- 403: Forbidden (user_id mismatch or task not owned by user)
- 404: Task not found

**Example Response**:
```json
{
  "id": "uuid-string",
  "user_id": "uuid-string",
  "title": "Task title",
  "description": "Task description",
  "completed": true,
  "priority": "medium",
  "tags": ["tag1", "tag2"],
  "due_date": "2023-12-31T10:00:00Z",
  "recurring_interval": "weekly",
  "created_at": "2023-12-01T10:00:00Z",
  "updated_at": "2023-12-01T11:00:00Z"
}
```

### Authentication Endpoints

#### POST /auth/signup
**Description**: Create a new user account

**Request Body**:
```json
{
  "email": "string (required)",
  "password": "string (required)"
}
```

**Response**:
- 201: User created, returns JWT token
- 400: Bad request (validation error)
- 409: Conflict (email already exists)

#### POST /auth/signin
**Description**: Authenticate user and return JWT token

**Request Body**:
```json
{
  "email": "string (required)",
  "password": "string (required)"
}
```

**Response**:
- 200: Authentication successful, returns JWT token
- 401: Unauthorized (invalid credentials)

## Error Responses

All error responses follow this format:
```json
{
  "error": "error message",
  "code": "error code"
}
```

### Common Error Codes
- 400: Bad Request - Validation or input error
- 401: Unauthorized - Invalid or missing authentication
- 403: Forbidden - User doesn't have permission
- 404: Not Found - Resource doesn't exist
- 409: Conflict - Resource already exists
- 500: Internal Server Error - Server-side error

## Security Considerations

1. All endpoints except authentication require valid JWT tokens
2. User ID in URL path must match the user ID in the JWT token
3. Users can only access their own tasks
4. Input validation is performed on all request bodies
5. JWT tokens expire after 7 days
6. Passwords are stored as secure hashes