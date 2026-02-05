import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("Environment variables:")
print(f"DATABASE_URL from env: {os.getenv('DATABASE_URL')}")

# Now try to import settings
from app.core.config import settings
print(f"Settings database_url: {settings.database_url}")