#!/usr/bin/env python3
"""
Test script to ensure .env file is loaded and database connects to Neon.
"""

import os
import sys

# Add the current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Load environment variables explicitly before importing settings
from dotenv import load_dotenv
load_dotenv()

print("Environment variables after manual loading:")
print(f"DATABASE_URL: {os.environ.get('DATABASE_URL')}")

# Now import settings
from app.core.config import settings

# Call the function to get the settings object
settings_obj = settings()
print(f"\nSettings DATABASE_URL: {settings_obj.database_url}")

is_neon = 'neon.tech' in settings_obj.database_url
print(f"Is Neon URL: {is_neon}")

if is_neon:
    print("\nSUCCESS: Settings correctly loaded Neon URL!")

    # Now try to connect to database
    print("\nTrying to connect to database...")
    try:
        from app.database.connection import get_engine
        engine = get_engine()

        # Test connection
        from sqlalchemy import text
        with engine.connect() as conn:
            result = conn.execute(text("SELECT version();"))
            version = result.fetchone()
            print(f"SUCCESS: Connected to database: {version[0][:50]}...")

            # Try to create tables
            from sqlmodel import SQLModel
            from app.models.user import User
            from app.models.task import Task

            print("Creating tables...")
            SQLModel.metadata.create_all(bind=engine)
            print("SUCCESS: Tables created successfully!")

            print("\nNeon database connection established successfully!")
            print("Backend is now connected to Neon serverless database!")

    except Exception as e:
        print(f"ERROR: Database connection failed: {str(e)}")

else:
    print("\nFAILURE: Settings did not load Neon URL")
    print("Make sure your .env file has the correct format:")
    print("DATABASE_URL=postgresql://...")