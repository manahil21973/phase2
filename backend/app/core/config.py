from pydantic_settings import BaseSettings
from typing import Optional
from urllib.parse import urlparse
import os
from dotenv import load_dotenv

# Load environment variables immediately when module is imported
import pathlib
dotenv_path = pathlib.Path(__file__).parent.parent.parent / ".env"  # Go from core/ to backend/
load_dotenv(dotenv_path=dotenv_path)


def get_database_url():
    """Get the database URL from environment or use default."""
    # Get the database URL from environment
    return os.getenv('DATABASE_URL', 'postgresql://localhost:5432/todo_app')


# Get the database URL before defining the Settings class
DATABASE_URL_VALUE = get_database_url()


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    """
    # Database settings - use the pre-loaded value
    database_url: str = DATABASE_URL_VALUE

    # Neon serverless specific settings
    neon_pooler_enabled: bool = True  # Enable Neon's connection pooling
    neon_pooler_host: Optional[str] = None  # Pooler host for Neon serverless

    # JWT settings
    jwt_secret_key: str = os.getenv('JWT_SECRET_KEY', 'your-super-secret-jwt-key-here')
    jwt_algorithm: str = os.getenv('JWT_ALGORITHM', 'HS256')
    access_token_expire_minutes: int = int(os.getenv('ACCESS_TOKEN_EXPIRE_MINUTES', '30'))

    # Better Auth integration
    better_auth_jwt_secret: str = os.getenv('BETTER_AUTH_JWT_SECRET', 'your-better-auth-jwt-secret')

    # Application settings
    debug: bool = os.getenv('DEBUG', 'False').lower() == 'true'
    environment: str = os.getenv('ENVIRONMENT', 'development')

    # API settings
    api_v1_prefix: str = "/api/v1"
    project_name: str = "Backend and Database for Todo Full-Stack Web Application"
    version: str = "1.0.0"
    description: str = "RESTful API for todo application with JWT authentication"

    # CORS settings
    allowed_origins: str = os.getenv('ALLOWED_ORIGIN', '*')  # In production, specify exact origins

    class Config:
        case_sensitive = True
        extra = "ignore"  # Ignore extra environment variables that aren't defined in the model


def validate_database_url(database_url_to_validate):
    """
    Validates the database URL format
    """
    try:
        parsed = urlparse(database_url_to_validate)

        # For SQLite URLs (which start with sqlite://), we don't need netloc
        if parsed.scheme == 'sqlite':
            # For SQLite, we just need to ensure the path is valid
            if not parsed.path:
                raise ValueError("Invalid SQLite URL format")
        else:
            # For other databases (PostgreSQL, etc.), validate scheme and netloc
            if not parsed.scheme or not parsed.netloc:
                raise ValueError("Invalid database URL format")
            if parsed.scheme not in ['postgresql', 'postgresql+psycopg2']:
                raise ValueError(f"Unsupported database scheme: {parsed.scheme}")
    except Exception as e:
        raise ValueError(f"Database URL validation failed: {str(e)}")


# Create settings instance after loading environment variables
settings = Settings()

# Validate the database URL after settings are loaded
validate_database_url(settings.database_url)