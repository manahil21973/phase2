import subprocess
import sys

# Run a completely fresh Python process to test settings
result = subprocess.run([
    sys.executable, '-c', '''
import sys
import os
sys.path.insert(0, os.getcwd())

# Print environment variable directly
import os
print(f"Direct os.environ DATABASE_URL: {repr(os.environ.get(\"DATABASE_URL\"))}")

# Import settings and check
from app.core.config import settings
print(f"Settings DATABASE_URL: {repr(settings.database_url)}")

is_neon = "neon.tech" in settings.database_url
print(f"Is Neon: {is_neon}")

if is_neon:
    print("SUCCESS: Settings correctly loaded Neon URL!")
else:
    print("FAILURE: Settings did not load Neon URL")
'''
], capture_output=True, text=True, cwd='.')

print("STDOUT:")
print(result.stdout)
if result.stderr:
    print("STDERR:")
    print(result.stderr)
print(f"Return code: {result.returncode}")