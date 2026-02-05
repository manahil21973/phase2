import asyncio
from sqlmodel import select
from app.models.user import User as UserModel
from app.database.connection import get_async_engine
from app.database.session import get_async_db
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.config import settings
import os
from dotenv import load_dotenv

# Load environment
load_dotenv()

print(f"Database URL: {settings.database_url}")

# Test database connection
async def test_db():
    try:
        # Use the async engine function
        engine = get_async_engine()

        async with AsyncSession(engine) as session:
            # Try to execute a simple query
            result = await session.execute(select(1))
            print("Database connection successful!")

            # Check if User table exists by trying to query it
            try:
                stmt = select(UserModel)
                result = await session.execute(stmt.limit(1))
                print("User table exists and is accessible!")
            except Exception as e:
                print(f"User table issue: {e}")

    except Exception as e:
        print(f"Database connection failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_db())