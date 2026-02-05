#!/usr/bin/env python3
"""
Standalone script to test Neon database connection with the updated URL
"""

import os
import sys
from pathlib import Path

# Add the backend directory to Python path
backend_dir = Path(__file__).parent.absolute()
sys.path.insert(0, str(backend_dir))

# Change to the backend directory to ensure .env is loaded
os.chdir(backend_dir)

# Explicitly load the .env file
from dotenv import load_dotenv
load_dotenv(dotenv_path=backend_dir / ".env")

# Now import the modules after environment is set up
from app.database.connection import get_engine
from app.core.config import settings
from sqlmodel import SQLModel
from sqlalchemy import text

def test_connection():
    """Test the database connection."""
    print("Testing database connection...")
    print(f"Connecting to database: {settings.database_url}")

    try:
        engine = get_engine()

        # Test basic connection
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1 as test, version() as version"))
            row = result.fetchone()
            if row and row[0] == 1:
                print("[SUCCESS] Database connection successful!")
                print(f"   Database version: {row[1]}")

                # Check if it's a Neon connection
                if 'neon.tech' in settings.database_url:
                    print("[SUCCESS] Confirmed: Connected to Neon database")
                else:
                    print("[WARNING] Note: Not connected to a Neon database")

                return True
            else:
                print("[ERROR] Database connection failed!")
                return False

    except Exception as e:
        print(f"[ERROR] Database connection failed: {str(e)}")
        return False

def create_tables():
    """Create all database tables."""
    print("\nInitializing database connection...")
    engine = get_engine()

    try:
        # Import models after engine is created
        from app.models.user import User
        from app.models.task import Task

        print("Creating database tables...")
        SQLModel.metadata.create_all(bind=engine)

        print("[SUCCESS] Database tables created successfully!")
        print("Tables created:")
        for table in SQLModel.metadata.tables.keys():
            print(f"  - {table}")

        return True

    except Exception as e:
        print(f"[ERROR] Error creating tables: {str(e)}")
        return False

if __name__ == "__main__":
    print("Testing Neon Serverless Database Connection")
    print("=" * 50)

    # Test connection first
    if not test_connection():
        print("\nCannot proceed without database connection.")
        sys.exit(1)

    # Create tables if connection is successful
    success = create_tables()

    if success:
        print("\n[SUCCESS] Database setup completed successfully!")
        print("Neon serverless database is ready for use!")
        print("Tables have been created in your Neon database")
    else:
        print("\n[ERROR] Database setup failed.")
        sys.exit(1)