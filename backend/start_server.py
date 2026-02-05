import os
import sys

# Change to the backend directory
backend_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(backend_dir)

# Load environment variables first
from dotenv import load_dotenv
load_dotenv()

# Now import and start the server
from main import app
import uvicorn

# Print database URL to confirm it's loaded correctly
from app.core.config import settings
print(f"Database URL: {settings.database_url[:50]}...")

if __name__ == "__main__":
    print("Starting server on http://localhost:8000")
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="debug")