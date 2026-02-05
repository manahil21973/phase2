from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import create_async_engine, AsyncEngine
from sqlalchemy.pool import QueuePool
from sqlmodel import Session
import logging

# Global engine instances - will be initialized when first accessed
_sync_engine_instance = None
_async_engine_instance = None


def get_engine():
    """
    Get the synchronous database engine instance with lazy initialization.
    This ensures the engine is created only after settings are loaded.
    """
    global _sync_engine_instance
    if _sync_engine_instance is None:
        from ..core.config import settings

        # Get the actual settings object (already instantiated)
        current_settings = settings

        # Check if we're connecting to Neon by looking for neon-specific indicators in the URL
        is_neon = 'neon.tech' in current_settings.database_url or 'neon' in current_settings.database_url

        if is_neon:
            # Neon serverless optimized settings
            engine_kwargs = {
                "poolclass": QueuePool,
                "pool_size": 2,           # Smaller pool for serverless
                "max_overflow": 4,        # Limit overflow connections
                "pool_pre_ping": True,    # Verify connections before use
                "pool_recycle": 60,       # Recycle connections more frequently (1 min)
                "pool_timeout": 30,       # Connection timeout
                "echo": current_settings.debug,   # Log SQL statements in debug mode
                "connect_args": {
                    "sslmode": "require",  # Force SSL for Neon
                }
            }

            # Log Neon-specific configuration
            logging.info("Configuring database engine for Neon serverless")
        else:
            # Standard PostgreSQL settings for local development
            engine_kwargs = {
                "poolclass": QueuePool,
                "pool_size": 10,
                "max_overflow": 20,
                "pool_pre_ping": True,    # Verify connections before use
                "pool_recycle": 300,      # Recycle connections every 5 minutes
                "echo": current_settings.debug,   # Log SQL statements in debug mode
            }

        _sync_engine_instance = create_engine(current_settings.database_url, **engine_kwargs)

    return _sync_engine_instance


def get_async_engine() -> AsyncEngine:
    """
    Get the asynchronous database engine instance with lazy initialization.
    This ensures the engine is created only after settings are loaded.
    """
    global _async_engine_instance
    if _async_engine_instance is None:
        from ..core.config import settings

        # Get the actual settings object (already instantiated)
        current_settings = settings

        # Check if we're connecting to Neon by looking for neon-specific indicators in the URL
        is_neon = 'neon.tech' in current_settings.database_url or 'neon' in current_settings.database_url

        # For async engine, we need to use an async driver
        # Update the database URL to use async driver if needed
        db_url = current_settings.database_url

        # Handle URL parameters for asyncpg
        if db_url.startswith("postgresql://"):
            # Replace with async driver
            db_url = db_url.replace("postgresql://", "postgresql+asyncpg://", 1)

            # Remove problematic parameters for asyncpg
            import re
            # Remove both sslmode and channel_binding parameters
            db_url = re.sub(r'[&?]sslmode=[^&]*', '', db_url)
            db_url = re.sub(r'[&?]channel_binding=[^&]*', '', db_url)
            # Clean up any double ampersands or trailing characters
            db_url = db_url.replace('?&', '?').replace('&&', '&').rstrip('&')

        if is_neon:
            # Neon serverless optimized settings for async
            engine_kwargs = {
                "poolclass": QueuePool,
                "pool_size": 2,           # Smaller pool for serverless
                "max_overflow": 4,        # Limit overflow connections
                "pool_pre_ping": True,    # Verify connections before use
                "pool_recycle": 60,       # Recycle connections more frequently (1 min)
                "pool_timeout": 30,       # Connection timeout
                "echo": current_settings.debug,   # Log SQL statements in debug mode
            }

            # Log Neon-specific configuration
            logging.info("Configuring async database engine for Neon serverless")
        else:
            # Standard PostgreSQL settings for local development
            engine_kwargs = {
                "poolclass": QueuePool,
                "pool_size": 10,
                "max_overflow": 20,
                "pool_pre_ping": True,    # Verify connections before use
                "pool_recycle": 300,      # Recycle connections every 5 minutes
                "echo": current_settings.debug,   # Log SQL statements in debug mode
            }

        _async_engine_instance = create_async_engine(db_url, **engine_kwargs)

    return _async_engine_instance


def get_session():
    """
    Generator that yields a database session.
    This function is typically used with FastAPI's Depends to inject database sessions.
    """
    engine = get_engine()
    with Session(engine) as session:
        yield session