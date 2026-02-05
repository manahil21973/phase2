import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("Environment variables:")
print(f"DATABASE_URL from os.getenv: {os.getenv('DATABASE_URL')}")

# Now import and check settings
from app.core.config import settings
configured_settings = settings()  # Call the function to get the settings object
print(f"Settings database_url: {configured_settings.database_url}")