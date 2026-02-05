from pydantic_settings import BaseSettings
import os
from datetime import timedelta


class Settings(BaseSettings):
    # JWT Configuration
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-default-dev-secret-key-change-in-production")
    ALGORITHM: str = os.getenv("ALGORITHM", "HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
    
    # Database Configuration (if needed)
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./todo_app.db")
    
    # Application Configuration
    APP_NAME: str = os.getenv("APP_NAME", "Todo Authentication API")
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"
    
    # Token refresh configuration
    REFRESH_TOKEN_EXPIRE_DAYS: int = int(os.getenv("REFRESH_TOKEN_EXPIRE_DAYS", "7"))


settings = Settings()
