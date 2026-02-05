import os
from dotenv import load_dotenv

# Load environment
load_dotenv()

print("Environment variables:")
print(f"DATABASE_URL from os.environ: {os.environ.get('DATABASE_URL')}")

# Import and test Settings directly
from pydantic_settings import BaseSettings
from urllib.parse import urlparse

class TestSettings(BaseSettings):
    database_url: str = "postgresql://localhost:5432/todo_app"

    class Config:
        env_file = ".env"
        case_sensitive = True

# Create an instance
test_settings = TestSettings()
print(f"TestSettings database_url: {test_settings.database_url}")

is_neon = 'neon.tech' in test_settings.database_url
print(f"Is Neon URL: {is_neon}")