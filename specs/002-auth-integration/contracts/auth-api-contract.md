# API Contracts: Authentication Endpoints

## Overview
This document defines the API contracts for authentication endpoints based on the functional requirements from the specification.

## Authentication Endpoints

### POST /api/auth/register
Register a new user account.

#### Request
```
POST /api/auth/register
Content-Type: application/json
```

**Body:**
```json
{
  "email": "user@example.com",
  "password": "SecurePassword123!",
  "confirm_password": "SecurePassword123!"
}
```

#### Response
**Success (201 Created):**
```json
{
  "id": "uuid-string",
  "email": "user@example.com",
  "created_at": "2026-01-23T10:00:00Z",
  "is_active": true,
  "email_verified": false
}
```

**Validation Error (400 Bad Request):**
```json
{
  "detail": [
    {
      "loc": ["body", "email"],
      "msg": "value is not a valid email address",
      "type": "value_error.email"
    }
  ]
}
```

**Conflict (409 Conflict):**
```json
{
  "detail": "Email already registered"
}
```

### POST /api/auth/login
Authenticate user and return JWT tokens.

#### Request
```
POST /api/auth/login
Content-Type: application/json
```

**Body:**
```json
{
  "email": "user@example.com",
  "password": "SecurePassword123!"
}
```

#### Response
**Success (200 OK):**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...refresh...",
  "token_type": "Bearer",
  "expires_in": 1800,
  "user": {
    "id": "uuid-string",
    "email": "user@example.com",
    "created_at": "2026-01-23T10:00:00Z",
    "is_active": true
  }
}
```

**Unauthorized (401 Unauthorized):**
```json
{
  "detail": "Incorrect email or password"
}
```

### POST /api/auth/logout
Logout the current user and invalidate the session.

#### Request
```
POST /api/auth/logout
Authorization: Bearer {access_token}
```

#### Response
**Success (200 OK):**
```json
{
  "message": "Successfully logged out"
}
```

**Unauthorized (401 Unauthorized):**
```json
{
  "detail": "Not authenticated"
}
```

### GET /api/auth/me
Get information about the currently authenticated user.

#### Request
```
GET /api/auth/me
Authorization: Bearer {access_token}
```

#### Response
**Success (200 OK):**
```json
{
  "id": "uuid-string",
  "email": "user@example.com",
  "created_at": "2026-01-23T10:00:00Z",
  "is_active": true,
  "last_login": "2026-01-23T10:00:00Z"
}
```

**Unauthorized (401 Unauthorized):**
```json
{
  "detail": "Not authenticated"
}
```

### POST /api/auth/refresh
Refresh the access token using a refresh token.

#### Request
```
POST /api/auth/refresh
Content-Type: application/json
```

**Body:**
```json
{
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...refresh..."
}
```

#### Response
**Success (200 OK):**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...new_access...",
  "token_type": "Bearer",
  "expires_in": 1800
}
```

**Unauthorized (401 Unauthorized):**
```json
{
  "detail": "Invalid refresh token"
}
```

## Protected Resource Access

### GET /api/todos
Access user's protected todo list (requires authentication).

#### Request
```
GET /api/todos
Authorization: Bearer {access_token}
```

#### Response
**Success (200 OK):**
```json
[
  {
    "id": "todo-uuid",
    "title": "Sample Todo",
    "completed": false,
    "created_at": "2026-01-23T10:00:00Z",
    "user_id": "user-uuid"
  }
]
```

**Unauthorized (401 Unauthorized):**
```json
{
  "detail": "Not authenticated"
}
```

## Error Response Format
All error responses follow this format:
```json
{
  "detail": "Human-readable error message"
}
```

Or for validation errors:
```json
{
  "detail": [
    {
      "loc": ["location", "of", "error"],
      "msg": "Human-readable error message",
      "type": "error_type"
    }
  ]
}
```