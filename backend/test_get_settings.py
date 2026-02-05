import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Test the get_settings function directly
from app.core.config import get_settings

print("Calling get_settings() function...")
settings_obj = get_settings()

print(f"Settings database_url: {settings_obj.database_url}")
is_neon = 'neon.tech' in settings_obj.database_url
print(f"Is Neon: {is_neon}")

if is_neon:
    print("SUCCESS: get_settings() worked correctly!")
else:
    print("FAILURE: get_settings() did not load Neon URL")

# Let's also test the settings() function
from app.core.config import settings
print("\nCalling settings() function...")
settings_obj2 = settings()
print(f"Settings database_url: {settings_obj2.database_url}")
is_neon2 = 'neon.tech' in settings_obj2.database_url
print(f"Is Neon: {is_neon2}")