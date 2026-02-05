import os
from dotenv import load_dotenv
import pathlib

# Get the path as used in the config file
current_file = pathlib.Path(__file__)
print(f"Current file: {current_file}")
print(f"Parent: {current_file.parent}")
print(f"Parent parent: {current_file.parent.parent}")

dotenv_path = current_file.parent.parent / ".env"
print(f"Calculated .env path: {dotenv_path}")
print(f"Does .env file exist: {dotenv_path.exists()}")

if dotenv_path.exists():
    print("Loading .env file...")
    load_dotenv(dotenv_path=dotenv_path)
    print(f"DATABASE_URL after loading: {os.environ.get('DATABASE_URL')}")
else:
    print(".env file does not exist at calculated path")