from sqlmodel import Session
from sqlmodel.ext.asyncio.session import AsyncSession
from typing import AsyncGenerator, Generator
from contextlib import contextmanager
from .connection import get_engine, get_async_engine


def get_db_session() -> Generator[Session, None, None]:
    """
    Get a synchronous database session using dependency injection pattern.
    This function can be used with FastAPI's Depends to inject database sessions.
    """
    engine = get_engine()
    with Session(engine) as session:
        yield session


async def get_async_db() -> AsyncGenerator[AsyncSession, None]:
    """
    Get an asynchronous database session using dependency injection pattern.
    This function can be used with FastAPI's Depends to inject async database sessions.
    """
    engine = get_async_engine()
    async with AsyncSession(engine) as session:
        yield session


@contextmanager
def db_transaction():
    """
    Context manager for database transactions.
    Automatically handles commit/rollback based on exception occurrence.
    """
    session = Session(engine)
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


def get_session_override():
    """
    Override function for testing purposes.
    Allows dependency injection to be overridden during testing.
    """
    yield Session(engine)