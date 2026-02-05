import subprocess
import sys
import os

# Create a simple test script to run in a fresh process
test_script = '''
import sys
import os
sys.path.insert(0, os.getcwd())

# Import and test the settings
from app.core.config import settings
print(f"Settings database_url: {settings.database_url}")
is_neon = "neon.tech" in settings.database_url
print(f"Is Neon URL: {is_neon}")

if is_neon:
    print("SUCCESS: Settings properly loaded Neon database URL from environment!")
else:
    print("ERROR: Settings still using default localhost URL")
'''

# Write to a temp file and run it
with open('temp_test.py', 'w') as f:
    f.write(test_script)

try:
    # Run in a fresh process
    result = subprocess.run([sys.executable, 'temp_test.py'],
                          cwd='.',
                          capture_output=True,
                          text=True,
                          env=os.environ.copy())

    print("=== OUTPUT ===")
    print("STDOUT:")
    print(result.stdout)
    if result.stderr:
        print("STDERR:")
        print(result.stderr)
    print(f"Return code: {result.returncode}")

finally:
    # Clean up
    if os.path.exists('temp_test.py'):
        os.remove('temp_test.py')