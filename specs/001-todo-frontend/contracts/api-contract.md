# API Contracts: Frontend UI for Todo Full-Stack Web Application

**Date**: 2026-01-17

## Authentication Endpoints

### POST /api/auth/register
Register a new user account

**Request**:
```json
{
  "email": "user@example.com",
  "password": "securePassword123",
  "name": "John Doe"
}
```

**Response (Success)**:
```json
{
  "success": true,
  "data": {
    "user": {
      "id": "uuid-string",
      "email": "user@example.com",
      "name": "John Doe",
      "createdAt": "2026-01-17T10:00:00Z"
    },
    "session": {
      "accessToken": "jwt-token-string",
      "expires": "2026-01-18T10:00:00Z"
    }
  },
  "error": null
}
```

**Response (Error)**:
```json
{
  "success": false,
  "data": null,
  "error": {
    "message": "Email already exists",
    "code": "EMAIL_EXISTS"
  }
}
```

### POST /api/auth/login
Authenticate a user and return session

**Request**:
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

**Response (Success)**:
```json
{
  "success": true,
  "data": {
    "user": {
      "id": "uuid-string",
      "email": "user@example.com",
      "name": "John Doe",
      "createdAt": "2026-01-17T10:00:00Z"
    },
    "session": {
      "accessToken": "jwt-token-string",
      "expires": "2026-01-18T10:00:00Z"
    }
  },
  "error": null
}
```

### GET /api/auth/session
Get current session information

**Headers**:
```
Authorization: Bearer {jwt-token}
```

**Response (Success)**:
```json
{
  "success": true,
  "data": {
    "user": {
      "id": "uuid-string",
      "email": "user@example.com",
      "name": "John Doe",
      "createdAt": "2026-01-17T10:00:00Z"
    },
    "session": {
      "expires": "2026-01-18T10:00:00Z"
    }
  },
  "error": null
}
```

## Task Management Endpoints

### GET /api/tasks
Retrieve user's tasks with pagination

**Headers**:
```
Authorization: Bearer {jwt-token}
```

**Query Parameters**:
- `page` (optional): Page number (default: 1)
- `pageSize` (optional): Items per page (default: 10)
- `status` (optional): Filter by status ('all', 'completed', 'pending')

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
        "createdAt": "2026-01-17T10:00:00Z",
        "updatedAt": "2026-01-17T10:00:00Z",
        "userId": "user-uuid-string"
      }
    ],
    "pagination": {
      "page": 1,
      "pageSize": 10,
      "total": 1,
      "hasNextPage": false
    }
  },
  "error": null
}
```

### POST /api/tasks
Create a new task

**Headers**:
```
Authorization: Bearer {jwt-token}
```

**Request**:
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
      "createdAt": "2026-01-17T10:00:00Z",
      "updatedAt": "2026-01-17T10:00:00Z",
      "userId": "user-uuid-string"
    }
  },
  "error": null
}
```

### PUT /api/tasks/{id}
Update an existing task

**Headers**:
```
Authorization: Bearer {jwt-token}
```

**Request**:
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
      "createdAt": "2026-01-17T10:00:00Z",
      "updatedAt": "2026-01-17T11:00:00Z",
      "userId": "user-uuid-string"
    }
  },
  "error": null
}
```

### DELETE /api/tasks/{id}
Delete a task

**Headers**:
```
Authorization: Bearer {jwt-token}
```

**Response (Success)**:
```json
{
  "success": true,
  "data": {
    "deletedId": "uuid-string"
  },
  "error": null
}
```

### PATCH /api/tasks/{id}/toggle
Toggle task completion status

**Headers**:
```
Authorization: Bearer {jwt-token}
```

**Response (Success)**:
```json
{
  "success": true,
  "data": {
    "task": {
      "id": "uuid-string",
      "title": "Task title",
      "description": "Task description",
      "completed": true,
      "createdAt": "2026-01-17T10:00:00Z",
      "updatedAt": "2026-01-17T11:00:00Z",
      "userId": "user-uuid-string"
    }
  },
  "error": null
}
```