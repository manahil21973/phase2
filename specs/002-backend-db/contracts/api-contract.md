# API Contracts: Backend and Database for Todo Full-Stack Web Application

**Date**: 2026-01-17

## Task Management Endpoints

### GET /api/tasks
Retrieve user's tasks with pagination

**Headers**:
```
Authorization: Bearer {jwt-token}
```

**Query Parameters**:
- `limit` (optional): Number of tasks to return (default: 20, max: 100)
- `offset` (optional): Number of tasks to skip (default: 0)

**Response (Success)**:
```json
{
  "success": true,
  "data": {
    "tasks": [
      {
        "id": "uuid-string",
        "title": "Complete project",
        "description": "Finish the project by deadline",
        "completed": false,
        "created_at": "2026-01-17T10:00:00Z",
        "updated_at": "2026-01-17T10:00:00Z",
        "user_id": "user-uuid-string"
      }
    ],
    "pagination": {
      "limit": 20,
      "offset": 0,
      "total": 1,
      "has_next": false
    }
  },
  "error": null
}
```

**Response Codes**:
- 200: Successful retrieval
- 401: Invalid or missing JWT token
- 403: Attempting to access another user's tasks
- 500: Internal server error

### POST /api/tasks
Create a new task

**Headers**:
```
Authorization: Bearer {jwt-token}
Content-Type: application/json
```

**Request Body**:
```json
{
  "title": "New task",
  "description": "Detailed description of the task",
  "completed": false
}
```

**Response (Success)**:
```json
{
  "success": true,
  "data": {
    "task": {
      "id": "uuid-string",
      "title": "New task",
      "description": "Detailed description of the task",
      "completed": false,
      "created_at": "2026-01-17T10:00:00Z",
      "updated_at": "2026-01-17T10:00:00Z",
      "user_id": "user-uuid-string"
    }
  },
  "error": null
}
```

**Response Codes**:
- 201: Task created successfully
- 400: Validation error (invalid input)
- 401: Invalid or missing JWT token
- 500: Internal server error

### GET /api/tasks/{id}
Retrieve a specific task

**Headers**:
```
Authorization: Bearer {jwt-token}
```

**Parameters**:
- `id` (path): Task ID

**Response (Success)**:
```json
{
  "success": true,
  "data": {
    "task": {
      "id": "uuid-string",
      "title": "Task title",
      "description": "Task description",
      "completed": false,
      "created_at": "2026-01-17T10:00:00Z",
      "updated_at": "2026-01-17T10:00:00Z",
      "user_id": "user-uuid-string"
    }
  },
  "error": null
}
```

**Response Codes**:
- 200: Successful retrieval
- 401: Invalid or missing JWT token
- 403: Attempting to access another user's task
- 404: Task not found
- 500: Internal server error

### PUT /api/tasks/{id}
Update an existing task

**Headers**:
```
Authorization: Bearer {jwt-token}
Content-Type: application/json
```

**Parameters**:
- `id` (path): Task ID

**Request Body**:
```json
{
  "title": "Updated task title",
  "description": "Updated description",
  "completed": true
}
```

**Response (Success)**:
```json
{
  "success": true,
  "data": {
    "task": {
      "id": "uuid-string",
      "title": "Updated task title",
      "description": "Updated description",
      "completed": true,
      "created_at": "2026-01-17T10:00:00Z",
      "updated_at": "2026-01-17T11:00:00Z",
      "user_id": "user-uuid-string"
    }
  },
  "error": null
}
```

**Response Codes**:
- 200: Task updated successfully
- 400: Validation error (invalid input)
- 401: Invalid or missing JWT token
- 403: Attempting to modify another user's task
- 404: Task not found
- 500: Internal server error

### DELETE /api/tasks/{id}
Soft delete a task

**Headers**:
```
Authorization: Bearer {jwt-token}
```

**Parameters**:
- `id` (path): Task ID

**Response (Success)**:
```json
{
  "success": true,
  "data": {
    "deleted_id": "uuid-string"
  },
  "error": null
}
```

**Response Codes**:
- 204: Task deleted successfully
- 401: Invalid or missing JWT token
- 403: Attempting to delete another user's task
- 404: Task not found
- 500: Internal server error

## Error Response Format

**General Error Response**:
```json
{
  "success": false,
  "data": null,
  "error": {
    "message": "Descriptive error message",
    "code": "ERROR_CODE_STRING"
  }
}
```

**Validation Error Response**:
```json
{
  "success": false,
  "data": null,
  "error": {
    "message": "Validation failed",
    "code": "VALIDATION_ERROR",
    "details": {
      "field_name": "specific validation error message"
    }
  }
}
```