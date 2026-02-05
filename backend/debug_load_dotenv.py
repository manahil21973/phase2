import os
import pathlib
from dotenv import load_dotenv
from pydantic_settings import BaseSettings

# Check environment before loading
print("Before load_dotenv:")
print(f"  os.environ.get('DATABASE_URL'): {repr(os.environ.get('DATABASE_URL'))}")

# Load .env file
dotenv_path = pathlib.Path(__file__).parent / ".env"
print(f"Loading .env file: {dotenv_path}")
load_dotenv(dotenv_path=dotenv_path)

# Check environment after loading
print("After load_dotenv:")
print(f"  os.environ.get('DATABASE_URL'): {repr(os.environ.get('DATABASE_URL'))}")

# Now define and instantiate Settings class
class TestSettings(BaseSettings):
    database_url: str = "default_value"

    class Config:
        case_sensitive = True
        extra = "ignore"

# Create an instance
print("Creating Settings instance...")
test_settings = TestSettings()
print(f"After Settings instantiation: {test_settings.database_url}")