import pathlib
import sys

# Test the exact path calculation from the config file
config_path = pathlib.Path("app/core/config.py").resolve()
print(f"Config file path: {config_path}")

# This mimics the calculation in the config file
calculated_path = config_path.parent.parent.parent / ".env"
print(f"Calculated .env path: {calculated_path}")
print(f"Does .env exist: {calculated_path.exists()}")

if calculated_path.exists():
    # Test loading
    from dotenv import load_dotenv
    load_dotenv(dotenv_path=calculated_path)
    print(f"DATABASE_URL from environment: {load_dotenv.__globals__.get('os', __import__('os')).environ.get('DATABASE_URL') if hasattr(load_dotenv, '__globals__') else 'Cannot access'}")

    # Let's try a different approach - just read the file directly
    with open(calculated_path, 'r') as f:
        content = f.read()
        for line in content.split('\n'):
            if line.startswith('DATABASE_URL='):
                print(f"DATABASE_URL from file: {line}")
                break
else:
    print("ERROR: .env file not found at calculated path")