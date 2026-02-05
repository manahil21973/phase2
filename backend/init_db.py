#!/usr/bin/env python3
"""
Script to initialize the database and create tables for Neon serverless.
"""

import asyncio
import sys
import os

# Change to the backend directory first to ensure .env is loaded properly
backend_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(backend_dir)

# Add the backend directory to the Python path
sys.path.insert(0, backend_dir)

# Import modules after changing directory to ensure .env is loaded
from sqlmodel import SQLModel, create_engine
from app.models.user import User
from app.models.task import Task

# Import settings and connection separately to ensure proper loading sequence
import importlib
from app.database import connection
importlib.reload(connection)  # Reload to pick up any changes
from app.database.connection import get_engine

# Reload settings module to ensure fresh loading after .env is loaded
import app.core.config
importlib.reload(app.core.config)
from app.core.config import settings


def create_tables():
    """Create all database tables."""
    print("Initializing database connection...")

    # Get the engine (this will use the Neon-optimized settings)
    engine = get_engine()

    print(f"Connecting to database: {settings.database_url.replace(settings.jwt_secret_key, '***') if hasattr(settings, 'jwt_secret_key') else settings.database_url}")

    try:
        # Create all tables
        print("Creating database tables...")
        SQLModel.metadata.create_all(bind=engine)

        print("✅ Database tables created successfully!")
        print("Tables created:")
        for table in SQLModel.metadata.tables.keys():
            print(f"  - {table}")

        return True

    except Exception as e:
        print(f"❌ Error creating tables: {str(e)}")
        return False


def test_connection():
    """Test the database connection."""
    print("Testing database connection...")

    try:
        engine = get_engine()

        # Test basic connection
        from sqlalchemy import text
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1 as test"))
            row = result.fetchone()
            if row and row[0] == 1:
                print("SUCCESS: Database connection successful!")
                return True
            else:
                print("ERROR: Database connection failed!")
                return False

    except Exception as e:
        print(f"ERROR: Database connection failed: {str(e)}")
        return False


if __name__ == "__main__":
    print("Initializing Neon Serverless Database Setup")
    print("=" * 50)

    # Test connection first
    if not test_connection():
        print("\nCannot proceed without database connection.")
        sys.exit(1)

    # Create tables
    success = create_tables()

    if success:
        print("\nDatabase setup completed successfully!")
        print("Neon serverless database is ready for use!")
        print("Tables have been created in your Neon database")
    else:
        print("\nDatabase setup failed.")
        sys.exit(1)