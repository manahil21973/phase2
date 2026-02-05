# Implementation Plan: Backend and Database for Todo Full-Stack Web Application

**Feature**: Backend and Database for Todo Full-Stack Web Application
**Branch**: `002-backend-db`
**Created**: 2026-01-17
**Status**: Draft

## Technical Context

This plan outlines the implementation of a backend API for a todo application with JWT authentication, PostgreSQL database, and complete CRUD operations. The implementation will use FastAPI with SQLModel ORM following the constraints specified in the feature specification.

### Architecture Overview

- **Framework**: FastAPI (Python)
- **ORM**: SQLModel
- **Database**: Neon Serverless PostgreSQL
- **Authentication**: JWT validation (issued by Better Auth)
- **Environment**: Configuration via environment variables
- **API Design**: RESTful endpoints with proper HTTP status codes

### Key Unknowns (NEEDS CLARIFICATION)

- Better Auth JWT token format and validation mechanism
- Neon Serverless PostgreSQL connection pooling configuration
- Rate limiting strategy for API endpoints
- Specific error response format requirements

## Constitution Check

Based on the project constitution (placeholder), this implementation will follow:
- Test-driven development principles
- Secure authentication and authorization
- Proper error handling and observability
- Security best practices for JWT validation

### Gate Evaluations

- ✅ **Security**: JWT token authentication will be implemented per requirements
- ✅ **Performance**: Proper indexing and connection pooling will be configured
- ✅ **Maintainability**: Clean architecture with dependency injection
- ✅ **Scalability**: Serverless PostgreSQL will support scaling needs

## Phase 0: Research & Resolution

### Research Tasks

#### 1. JWT Validation Approach

**Decision**: Use FastAPI dependency for JWT validation
**Rationale**: Required by feature specification (FR-002, FR-015)
**Implementation**:
- Create JWT validation dependency function
- Extract user_id from token claims
- Return user_id for ownership validation
- Handle token expiration and invalid tokens appropriately

**Alternatives considered**:
- Middleware approach: Would complicate dependency injection
- Decorator approach: Would be less reusable across endpoints

#### 2. Task Schema Design

**Decision**: Implement extensible task schema with soft delete
**Rationale**: Supports task lifecycle requirements (FR-011) while allowing future extensions
**Implementation**:
- Task model with id, title, description, completed, timestamps, user_id, deleted_at
- Proper constraints and validation
- Indexes for efficient querying by user_id and timestamps

**Alternatives considered**:
- Minimal schema: Would limit future extensibility
- Hard delete only: Would not support recovery scenarios

#### 3. Soft Delete vs Hard Delete

**Decision**: Implement soft delete with deleted_at timestamp
**Rationale**: Supports complete task lifecycle (FR-007) while maintaining data integrity
**Implementation**:
- Add deleted_at field to Task model
- Modify queries to exclude soft-deleted records by default
- Provide option for admin/undelete operations if needed

**Alternatives considered**:
- Hard delete only: Would permanently lose data
- Separate archive table: Would add complexity without clear benefits

#### 4. Indexing Strategy

**Decision**: Index user_id and created_at for optimal query performance
**Rationale**: Supports pagination and user isolation requirements (FR-003, FR-010)
**Implementation**:
- B-tree index on user_id for ownership queries
- Composite index on user_id and created_at for chronological ordering
- Index on completed field if filtering becomes common

**Alternatives considered**:
- No indexing: Would result in poor performance
- Over-indexing: Would slow down write operations

#### 5. Pagination Approach

**Decision**: Use offset-based pagination with limit/offset parameters
**Rationale**: Simple to implement and understand while meeting requirements (FR-010)
**Implementation**:
- Accept limit and offset query parameters
- Return paginated results with metadata
- Default page size of 20, maximum of 100

**Alternatives considered**:
- Cursor-based pagination: More complex but better for large datasets
- Page-number based: Less flexible than offset-based

## Phase 1: Data Model & Contracts

### Data Model: Task Entity

```
Task {
  id: UUID (primary key)
  title: str (required, max 255 chars)
  description: str (optional, max 1000 chars)
  completed: bool (default: false)
  created_at: DateTime (server-generated)
  updated_at: DateTime (server-generated)
  deleted_at: DateTime (nullable, for soft delete)
  user_id: UUID (foreign key to User)
}
```

### Data Model: User Entity

```
User {
  id: UUID (primary key)
  external_id: str (reference to Better Auth user ID)
  created_at: DateTime (server-generated)
  updated_at: DateTime (server-generated)
}
```

### API Contract Specifications

#### Task Management Endpoints
```
GET /api/tasks - Retrieve user's tasks with pagination
  Query params: limit (int, default 20, max 100), offset (int, default 0)
  Headers: Authorization: Bearer {jwt-token}
  Response: 200 with tasks array and pagination metadata
            401 for invalid token
            403 for cross-user access attempt

POST /api/tasks - Create new task
  Headers: Authorization: Bearer {jwt-token}
  Request body: {title: string, description?: string, completed?: bool}
  Response: 201 with created task
            400 for validation errors
            401 for invalid token

GET /api/tasks/{id} - Retrieve specific task
  Headers: Authorization: Bearer {jwt-token}
  Response: 200 with task data
            401 for invalid token
            403 for cross-user access
            404 for non-existent task

PUT /api/tasks/{id} - Update task
  Headers: Authorization: Bearer {jwt-token}
  Request body: {title?: string, description?: string, completed?: bool}
  Response: 200 with updated task
            400 for validation errors
            401 for invalid token
            403 for cross-user access
            404 for non-existent task

DELETE /api/tasks/{id} - Delete task (soft delete)
  Headers: Authorization: Bearer {jwt-token}
  Response: 204 for successful deletion
            401 for invalid token
            403 for cross-user access
            404 for non-existent task
```

### Component Architecture

#### Directory Structure
```
/backend
  /app
    /models (SQLModel definitions)
      /user.py
      /task.py
    /schemas (Pydantic models for API)
      /user.py
      /task.py
    /database (database setup and session management)
      /connection.py
      /session.py
    /auth (authentication and authorization)
      /jwt.py
      /dependencies.py
    /api (API routes)
      /v1 (version 1 routes)
        /tasks.py
        /dependencies.py
    /core (configuration and settings)
      /config.py
      /security.py
    /utils (utility functions)
      /exceptions.py
      /helpers.py
    /main.py (FastAPI application)
  /alembic (database migrations)
    /versions/
    /env.py
    /script.py.mako
  /tests
    /unit/
    /integration/
  requirements.txt
  .env.example
  alembic.ini
```

## Phase 2: Implementation Approach

### 1. Database Models and Schema

**Objective**: Create SQLModel models for User and Task entities
**Components**:
- User model with external_id reference to Better Auth
- Task model with user relationship and soft delete capability
- Proper indexes and constraints

**Steps**:
1. Define User model in `/app/models/user.py`
2. Define Task model in `/app/models/task.py`
3. Create database connection in `/app/database/connection.py`
4. Set up session management in `/app/database/session.py`
5. Test database connectivity

### 2. Authentication Infrastructure

**Objective**: Implement JWT validation for user identification
**Components**:
- JWT validation dependency
- User extraction from token claims
- Proper error handling for invalid tokens

**Steps**:
1. Create JWT utilities in `/app/auth/jwt.py`
2. Implement authentication dependency in `/app/auth/dependencies.py`
3. Test JWT validation with valid/invalid tokens
4. Implement proper error responses

### 3. API Endpoints for Task Management

**Objective**: Create complete CRUD operations for tasks
**Components**:
- GET /api/tasks - List user's tasks with pagination
- POST /api/tasks - Create new task
- GET /api/tasks/{id} - Get specific task
- PUT /api/tasks/{id} - Update task
- DELETE /api/tasks/{id} - Delete task (soft delete)

**Steps**:
1. Create task API routes in `/app/api/v1/tasks.py`
2. Implement GET /api/tasks with pagination
3. Implement POST /api/tasks with validation
4. Implement GET /api/tasks/{id} with ownership check
5. Implement PUT /api/tasks/{id} with ownership check
6. Implement DELETE /api/tasks/{id} with soft delete
7. Add proper response models and status codes

### 4. Configuration and Environment Management

**Objective**: Set up environment-based configuration
**Components**:
- Settings management
- Database URL configuration
- JWT secret configuration
- Environment variable validation

**Steps**:
1. Create settings model in `/app/core/config.py`
2. Set up environment variable loading
3. Configure database connection settings
4. Configure JWT validation settings
5. Test configuration in different environments

### 5. Error Handling and Response Formatting

**Objective**: Implement consistent error responses
**Components**:
- Custom exception handlers
- Standardized error response format
- Proper HTTP status code mapping

**Steps**:
1. Create exception models in `/app/utils/exceptions.py`
2. Implement exception handlers in main app
3. Standardize error response format
4. Map exceptions to proper HTTP status codes
5. Test error scenarios

### 6. Database Migrations

**Objective**: Set up Alembic for database schema management
**Components**:
- Alembic configuration
- Initial migration for User and Task tables
- Migration scripts for future schema changes

**Steps**:
1. Initialize Alembic in project
2. Configure alembic.ini for SQLModel
3. Create initial migration for User and Task models
4. Test migration application
5. Document migration process

## Phase 3: Testing Strategy

### Unit Testing
- Test individual functions and utilities
- Test database model methods
- Test JWT validation logic
- Test configuration loading

### Integration Testing
- Test API endpoints with authenticated requests
- Test cross-user access prevention
- Test database operations and transactions
- Test pagination functionality

### End-to-End Testing
- Complete user journey testing
- Test all CRUD operations
- Test error scenarios
- Test authentication flows

## Risk Analysis & Mitigation

### High-Risk Areas
1. **JWT Integration**: Better Auth token format might differ from expected
   - *Mitigation*: Validate token structure early in development

2. **Database Performance**: Large datasets might cause performance issues
   - *Mitigation*: Implement proper indexing and pagination from start

3. **Security Vulnerabilities**: Improper user isolation could expose data
   - *Mitigation*: Implement strict ownership validation with every request

### Success Metrics
- All functional requirements (FR-001 through FR-015) are implemented
- Success criteria (SC-001 through SC-008) are met
- API responds within 200ms average (SC-001)
- Authentication prevents 100% of unauthorized access (SC-003)
- Data persists across application restarts (SC-007)