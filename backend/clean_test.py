import subprocess
import sys

# Run the test in a completely fresh Python process
result = subprocess.run([
    sys.executable, '-c', '''
import sys
sys.path.insert(0, ".")

# Import and test the settings
from app.core.config import settings
print(f"Clean test - Settings database_url: {settings.database_url}")
is_neon = "neon.tech" in settings.database_url
print(f"Is Neon URL: {is_neon}")

if is_neon:
    print("SUCCESS: Settings properly loaded Neon database URL from environment!")
else:
    print("ERROR: Settings still using default localhost URL")
'''
], cwd='.', capture_output=True, text=True)

print("STDOUT:")
print(result.stdout)
if result.stderr:
    print("STDERR:")
    print(result.stderr)
print(f"Return code: {result.returncode}")