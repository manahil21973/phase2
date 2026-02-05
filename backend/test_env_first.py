import os
import sys

# Add the current directory to Python path to ensure we can import from app
sys.path.insert(0, os.getcwd())

# Clear any previously cached modules that might have settings
modules_to_clear = [k for k in sys.modules.keys() if k.startswith('app')]
for module in modules_to_clear:
    del sys.modules[module]

# Load environment variables FIRST before any imports
from dotenv import load_dotenv
load_dotenv()

print("Environment variables after loading .env:")
print(f"DATABASE_URL from os.getenv: {os.getenv('DATABASE_URL')}")

# Now import the settings
from app.core.config import settings

# Get the settings object directly (it's now an instance, not a function)
print(f"Settings database_url: {settings.database_url}")

# Check if it's a Neon URL
is_neon = 'neon.tech' in settings.database_url
print(f"Is Neon URL: {is_neon}")

if is_neon:
    print("SUCCESS: Successfully loaded Neon database URL from environment!")
else:
    print("ERROR: Still using default localhost URL - environment not loaded properly")