import sys
import os

# Add the backend directory to sys.path so imports work correctly
# Vercel runs from the root of the repository
sys.path.append(os.path.join(os.getcwd(), "backend"))

from app.main import app
