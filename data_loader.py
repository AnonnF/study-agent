import json
from pathlib import Path

def load_courses() -> dict:
    base_dir = Path(__file__).resolve().parent
    target_path = base_dir / "data" / "courses.json"
    
    with (target_path.open("r", encoding="utf-8") as f):
        return json.load(f)