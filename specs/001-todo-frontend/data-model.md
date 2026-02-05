# Data Models: Frontend UI for Todo Full-Stack Web Application

**Date**: 2026-01-17

## Task Entity

**Description**: Represents a user's todo item with properties like title, description, completion status, and timestamps

**Fields**:
- `id`: string (UUID) - Unique identifier for the task
- `title`: string (required, max 255 chars) - The task title
- `description`: string (optional, max 1000 chars) - Detailed description of the task
- `completed`: boolean (default: false) - Whether the task is completed
- `createdAt`: Date (server-generated) - Timestamp when the task was created
- `updatedAt`: Date (server-generated) - Timestamp when the task was last updated
- `userId`: string (foreign key to User) - Reference to the user who owns the task

**Validation Rules**:
- Title is required and must be between 1-255 characters
- Description, if provided, must be 1000 characters or less
- Completed defaults to false if not specified
- userId must reference an existing user

**State Transitions**:
- `pending` → `completed`: When user toggles completion status
- `completed` → `pending`: When user toggles completion status back

## User Entity

**Description**: Represents a registered user with authentication credentials and personal todo lists

**Fields**:
- `id`: string (UUID) - Unique identifier for the user
- `email`: string (unique, required) - User's email address for authentication
- `name`: string (optional) - User's display name
- `createdAt`: Date (server-generated) - Timestamp when the user account was created
- `updatedAt`: Date (server-generated) - Timestamp when the user account was last updated

**Validation Rules**:
- Email is required and must be a valid email format
- Email must be unique across all users
- Name, if provided, must be 100 characters or less

## Filter Entity

**Description**: Represents the current state of task filtering (All, Completed, Pending)

**Fields**:
- `status`: enum('all', 'completed', 'pending') (default: 'all') - Current filter status

**Validation Rules**:
- Status must be one of the allowed values ('all', 'completed', 'pending')
- Default to 'all' if not specified

## Session Entity (Runtime)

**Description**: Represents the current authenticated user session

**Fields**:
- `user`: User object - The authenticated user data
- `expires`: Date - Expiration timestamp for the session
- `accessToken`: string - JWT token for API authentication

**Validation Rules**:
- Session must contain valid user data
- Session must not be expired
- Access token must be valid for API calls

## API Response Format

**Standard Response Structure**:
```
{
  "success": boolean,
  "data": any | null,
  "error": {
    "message": string,
    "code": string
  } | null
}
```

**Task List Response**:
```
{
  "success": true,
  "data": {
    "tasks": Task[],
    "pagination": {
      "page": number,
      "pageSize": number,
      "total": number,
      "hasNextPage": boolean
    }
  },
  "error": null
}
```

**Validation Error Response**:
```
{
  "success": false,
  "data": null,
  "error": {
    "message": "Validation failed",
    "code": "VALIDATION_ERROR",
    "details": {
      "field": "error_message"
    }
  }
}
```