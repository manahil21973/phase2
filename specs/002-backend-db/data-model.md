# Data Models: Backend and Database for Todo Full-Stack Web Application

**Date**: 2026-01-17

## Task Entity

**Description**: Represents a user's todo item with properties like title, description, completion status, and timestamps

**Fields**:
- `id`: UUID (Primary Key) - Unique identifier for the task
- `title`: String (required, max 255 chars) - The task title
- `description`: String (optional, max 1000 chars) - Detailed description of the task
- `completed`: Boolean (default: false) - Whether the task is completed
- `created_at`: DateTime (server-generated) - Timestamp when the task was created
- `updated_at`: DateTime (server-generated) - Timestamp when the task was last updated
- `deleted_at`: DateTime (nullable) - Timestamp when the task was soft deleted (null if active)
- `user_id`: UUID (Foreign Key to User) - Reference to the user who owns the task

**Validation Rules**:
- Title is required and must be between 1-255 characters
- Description, if provided, must be 1000 characters or less
- Completed defaults to false if not specified
- user_id must reference an existing user

**Indexes**:
- Primary Key: id
- Foreign Key: user_id (indexed for ownership queries)
- Composite: (user_id, created_at) for chronological ordering
- Soft Delete: Include deleted_at in relevant indexes

**State Transitions**:
- `active` → `completed`: When user marks task as completed
- `completed` → `active`: When user unmarks task completion
- `active/completed` → `soft_deleted`: When user deletes task (deleted_at timestamp set)
- `soft_deleted` → `active`: When admin restores task (deleted_at set to null)

## User Entity

**Description**: Represents an authenticated user with unique identifier that owns tasks; attributes include id, authentication details

**Fields**:
- `id`: UUID (Primary Key) - Unique identifier for the user
- `external_id`: String (required, unique) - Reference to Better Auth user ID
- `created_at`: DateTime (server-generated) - Timestamp when the user record was created
- `updated_at`: DateTime (server-generated) - Timestamp when the user record was last updated

**Validation Rules**:
- external_id is required and must be unique across all users
- external_id must match the format from Better Auth
- id must be a valid UUID

**Indexes**:
- Primary Key: id
- Unique: external_id (for joining with Better Auth)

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
      "limit": number,
      "offset": number,
      "total": number,
      "has_next": boolean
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

## Database Schema

**PostgreSQL Tables**:

**users table**:
```
CREATE TABLE users (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  external_id VARCHAR(255) NOT NULL UNIQUE,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW() NOT NULL,
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW() NOT NULL
);

CREATE INDEX idx_users_external_id ON users(external_id);
```

**tasks table**:
```
CREATE TABLE tasks (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  title VARCHAR(255) NOT NULL,
  description TEXT,
  completed BOOLEAN DEFAULT FALSE NOT NULL,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW() NOT NULL,
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW() NOT NULL,
  deleted_at TIMESTAMP WITH TIME ZONE,
  user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE
);

CREATE INDEX idx_tasks_user_id ON tasks(user_id);
CREATE INDEX idx_tasks_user_created ON tasks(user_id, created_at DESC);
CREATE INDEX idx_tasks_completed ON tasks(completed) WHERE deleted_at IS NULL;
CREATE INDEX idx_tasks_deleted_at ON tasks(deleted_at) WHERE deleted_at IS NOT NULL;
```