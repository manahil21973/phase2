import sys
import os

# Clear module cache to force fresh import
modules_to_clear = []
for module_name in sys.modules:
    if module_name.startswith('app'):
        modules_to_clear.append(module_name)

for module_name in modules_to_clear:
    del sys.modules[module_name]

print("Modules cleared from cache.")

# Now import and check the settings
print("Importing settings...")
from app.core.config import settings

print(f"Settings database_url: {settings.database_url}")
is_neon = 'neon.tech' in settings.database_url
print(f"Is Neon URL: {is_neon}")

if is_neon:
    print("SUCCESS: Settings loaded Neon URL correctly!")
else:
    print("ERROR: Settings still using localhost URL")

# Let's also check what environment variables are available
print("\nEnvironment variables containing 'DATABASE':")
for key, value in os.environ.items():
    if 'DATABASE' in key.upper():
        print(f"  {key}: {value}")