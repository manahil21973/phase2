import pathlib

# Simulate the path calculation from app/core/config.py
config_file = pathlib.Path("app/core/config.py")  # Relative path for simulation
print(f"Config file: {config_file}")

# This is the calculation from the fixed config file
calculated_path = config_file.parent.parent / ".env"
print(f"Calculated path: {calculated_path}")

# Let's test with the absolute path
absolute_config_file = pathlib.Path(__file__).parent / "app/core/config.py"
print(f"Absolute config file: {absolute_config_file}")

actual_calculated_path = absolute_config_file.parent.parent / ".env"
print(f"Actual calculated path: {actual_calculated_path}")
print(f"Does .env file exist at calculated path: {actual_calculated_path.exists()}")

if actual_calculated_path.exists():
    print("SUCCESS: .env file found at the calculated path!")
else:
    print("ERROR: .env file not found at the calculated path")

    # Let's also check the actual backend directory
    backend_dir = pathlib.Path(__file__).parent
    env_file = backend_dir / ".env"
    print(f"Checking .env file in backend dir: {env_file}")
    print(f"Exists: {env_file.exists()}")