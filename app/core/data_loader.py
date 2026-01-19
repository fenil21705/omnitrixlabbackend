import csv
import os
from app.core.config import DATA_PATH, STAT_COLS

_data = []
_index = {}

def load_data():
    global _data, _index

    if not _data:
        try:
            with open(DATA_PATH, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                
                # Normalize headers: strip and lower
                reader.fieldnames = [name.strip().lower() for name in reader.fieldnames]
                
                for row in reader:
                    # Clean and normalize
                    cleaned_row = {
                        "id": row.get("id", "").strip(),
                        "display_name": row.get("display_name", "").strip(),
                        "original_name": row.get("original_name", "").strip(),
                        "image_url": row.get("image_url", "").strip(),
                        "super_powers": row.get("super_powers", "").strip() or ""
                    }
                    
                    # Convert stats to float (default to 0.0)
                    for col in STAT_COLS:
                        val = row.get(col, "0").strip()
                        try:
                            cleaned_row[col] = float(val) if val else 0.0
                        except ValueError:
                            cleaned_row[col] = 0.0
                            
                    _data.append(cleaned_row)
                    
            # Build index
            _index = {row["id"]: row for row in _data}
            
        except FileNotFoundError:
            print(f"Error: Data file not found at {DATA_PATH}")
            return [], {}

    return _data, _index

# Compatibility helper to mimic pandas-like behavior for other services
# Instead of returning a DataFrame, services will now maintain lists of dicts
