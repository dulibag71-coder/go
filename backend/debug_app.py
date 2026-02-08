import traceback
import sys
import os

# Add the current directory to sys.path
sys.path.append(os.getcwd())

try:
    from app.main import app
    print("App imported successfully")
except Exception as e:
    print("Error importing app:")
    traceback.print_exc()
