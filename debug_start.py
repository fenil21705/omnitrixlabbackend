import sys
import os

# Ensure current directory is in path
sys.path.append(os.getcwd())

try:
    print("Attempting to import app.main...")
    from app.main import app
    print("Successfully imported app.main")
    
    print("Attempting to load data...")
    from app.core.data_loader import load_data
    data, index = load_data()
    print(f"Data loaded. Items: {len(data)}")
    
    if len(data) == 0:
        print("WARNING: Data is empty!")
        
except Exception as e:
    print(f"CRITICAL ERROR: {e}")
    import traceback
    traceback.print_exc()
