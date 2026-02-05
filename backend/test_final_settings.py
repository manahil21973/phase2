import os
import sys
sys.path.insert(0, '.')

# Clear module cache to ensure fresh import
if 'app.core.config' in sys.modules:
    del sys.modules['app.core.config']

# Import and test
from app.core.config import settings

print(f"Settings database_url: {settings.database_url}")
is_neon = 'neon.tech' in settings.database_url
print(f"Is Neon URL: {is_neon}")

if is_neon:
    print("SUCCESS: Settings properly loaded Neon database URL from environment!")
else:
    print("ERROR: Settings still using default localhost URL")