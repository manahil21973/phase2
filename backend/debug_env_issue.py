import os
from dotenv import load_dotenv

print("BEFORE loading .env:")
print(f"  os.environ.get('DATABASE_URL'): {os.environ.get('DATABASE_URL')}")

# Load the .env file
load_dotenv()

print("AFTER loading .env:")
print(f"  os.environ.get('DATABASE_URL'): {os.environ.get('DATABASE_URL')}")

# Now test the Settings class
from pydantic_settings import BaseSettings

class TestSettings(BaseSettings):
    database_url: str = "default_value"

# Create an instance
settings = TestSettings()
print(f"Settings database_url: {settings.database_url}")