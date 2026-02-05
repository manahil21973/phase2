import pathlib

# Simulate the path construction in get_settings function
config_file = pathlib.Path("app/core/config.py")
print(f"Config file: {config_file}")

calculated_path = config_file.parent.parent.parent / ".env"
print(f"Calculated path: {calculated_path}")

# Now test with actual file path
actual_config_file = pathlib.Path(__file__).parent / "app/core/config.py"
print(f"Actual config file: {actual_config_file}")

actual_calculated_path = actual_config_file.parent.parent.parent / ".env"
print(f"Actual calculated path: {actual_calculated_path}")
print(f"Path exists: {actual_calculated_path.exists()}")

# Check what's in the current directory
backend_dir = pathlib.Path(__file__).parent
env_file = backend_dir / ".env"
print(f"Backend .env file: {env_file}")
print(f"Backend .env exists: {env_file.exists()}")

# Let's see the actual structure
print("\nDirectory structure:")
for item in backend_dir.iterdir():
    print(f"  {item.name} {'(dir)' if item.is_dir() else '(file)'}")