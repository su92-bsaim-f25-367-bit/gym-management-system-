import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

class FileHandler:
    @staticmethod
    def load(filename):
        path = DATA_DIR / filename
        if not path.exists():
            return []
        try:
            with path.open("r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []

    @staticmethod
    def save(filename, records):
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        path = DATA_DIR / filename
        temp_path = path.with_suffix(".tmp")
        with temp_path.open("w", encoding="utf-8") as file:
            json.dump(records, file, indent=4, ensure_ascii=False)
        temp_path.replace(path)

    @staticmethod
    def append(filename, record):
        records = FileHandler.load(filename)
        records.append(record)
        FileHandler.save(filename, records)
