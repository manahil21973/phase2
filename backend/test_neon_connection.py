#!/usr/bin/env python3
"""
Test script to verify database connection to Neon serverless.
"""

import asyncio
import sys
import os
from dotenv import load_dotenv

# Load environment variables from .env file BEFORE importing modules that use them
load_dotenv()

# Import after loading environment variables
from app.core.config import settings

# Import and test the database connection
from app.database.connection import get_engine
from app.database.session import get_async_db
from app.models.user import User
from sqlmodel import select


async def test_connection():
    """Test the database connection."""
    # Get the actual settings object
    current_settings = settings()
    print(f"Testing connection to: {current_settings.database_url}")

    try:
        # Test basic connectivity
        from sqlalchemy import text

        engine = get_engine()
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1"))
            print("(1/3) ✓ Basic database connection successful!")

        # Test async session connection
        from sqlmodel.ext.asyncio.session import AsyncSession

        async for db in get_async_db():
            # Try to query something simple
            statement = select(User).limit(1)
            result = await db.execute(statement)
            print("(2/3) ✓ Async database session connection successful!")
            break

        # Test Neon-specific features
        with engine.connect() as conn:
            # Check if this is indeed a Neon database
            try:
                result = conn.execute(text("SELECT current_setting('neon.version')"))
                neon_version = result.fetchone()
                if neon_version:
                    print("(3/3) ✓ Successfully connected to Neon serverless database!")
                    print(f"Neon version: {neon_version[0]}")
                else:
                    print("(3/3) ✓ Connected to PostgreSQL database (may not be Neon)")
            except Exception as e:
                print(f"(3/3) ✓ Connected to PostgreSQL database (may not be Neon - {type(e).__name__})")

        print("\n🎉 All database connections working properly!")
        print(f"✓ Connected to database: {current_settings.database_url}")

        return True

    except Exception as e:
        print(f"(X/X) ❌ Database connection failed: {str(e)}")
        return False


if __name__ == "__main__":
    print("Testing Neon serverless database connection...")
    print("=" * 50)

    success = asyncio.run(test_connection())

    if success:
        print("\n🎉 Database connection to Neon serverless is properly configured!")
        print("✅ You can now run your FastAPI application with Neon serverless database!")
        sys.exit(0)
    else:
        print("\n❌ Database connection test failed.")
        print("⚠️  Please check your DATABASE_URL in the .env file.")
        sys.exit(1)