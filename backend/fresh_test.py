# Fresh test to confirm the settings work
from app.core.config import settings

print(f"Fresh test - Settings database_url: {settings.database_url}")
is_neon = 'neon.tech' in settings.database_url
print(f"Is Neon URL: {is_neon}")

if is_neon:
    print("SUCCESS: Settings properly loaded Neon database URL from environment!")
else:
    print("ERROR: Settings still using default localhost URL")