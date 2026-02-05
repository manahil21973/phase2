# Quickstart Guide: Backend and Database for Todo Full-Stack Web Application

**Date**: 2026-01-17

## Setup Instructions

### Prerequisites
- Python 3.9+
- PostgreSQL (or access to Neon Serverless PostgreSQL)
- Poetry or pip for dependency management

### Environment Variables
Create a `.env` file in the backend root with:
```
DATABASE_URL=postgresql://username:password@host:port/database_name
JWT_SECRET_KEY=your-super-secret-jwt-key
BETTER_AUTH_JWT_SECRET=your-better-auth-jwt-secret
DEBUG=False
```

### Installation Steps
1. Clone the repository
```bash
git clone <repository-url>
cd backend
```

2. Install dependencies (using poetry recommended)
```bash
poetry install
# or with pip
pip install -r requirements.txt
```

3. Set up the database
```bash
# Run database migrations
poetry run alembic upgrade head
# or
alembic upgrade head
```

4. Run the development server
```bash
poetry run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Development Workflow

### Running the Application
```bash
# Development with auto-reload
poetry run uvicorn app.main:app --reload

# Production
poetry run uvicorn app.main:app --workers 4
```

### Running Tests
```bash
# Run all tests
poetry run pytest

# Run with coverage
poetry run pytest --cov=app
```

### Managing Database Migrations
```bash
# Create a new migration
poetry run alembic revision --autogenerate -m "Migration description"

# Apply migrations
poetry run alembic upgrade head

# Downgrade migrations
poetry run alembic downgrade -1
```

## Key Technologies Used

- **FastAPI**: Modern, fast web framework for building APIs with Python
- **SQLModel**: SQL databases and Pydantic for type validation
- **PostgreSQL**: Robust, open-source database
- **Neon**: Serverless PostgreSQL platform
- **Pydantic**: Data validation and settings management
- **Alembic**: Database migration management

## Important Directories

- `/app` - Main application code
  - `/models` - SQLModel database models
  - `/schemas` - Pydantic API schemas
  - `/database` - Database connection and session management
  - `/auth` - Authentication and authorization logic
  - `/api` - API routes and endpoints
  - `/core` - Configuration and core utilities
  - `/utils` - Helper functions and utilities
- `/alembic` - Database migration configurations
- `/tests` - Unit and integration tests

## API Usage Examples

### Creating a Task
```bash
curl -X POST http://localhost:8000/api/tasks \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title": "My new task", "description": "Task description"}'
```

### Getting User's Tasks
```bash
curl -X GET "http://localhost:8000/api/tasks?limit=10&offset=0" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN"
```

### Updating a Task
```bash
curl -X PUT http://localhost:8000/api/tasks/TASK_ID \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title": "Updated task title", "completed": true}'
```

## Authentication

The API uses JWT tokens issued by Better Auth for authentication. All endpoints require a valid JWT token in the Authorization header:
```
Authorization: Bearer {jwt-token}
```

Tokens are validated server-side and user identity is extracted from the token claims to enforce ownership validation.