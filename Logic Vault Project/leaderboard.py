"""leaderboard.py - JSON leaderboard helpers (Version 2)."""
import json
from datetime import datetime

FILE_NAME = "leaderboard.json"


def load():
    try:
        with open(FILE_NAME, encoding="utf-8") as handle:
            data = json.load(handle)
    except FileNotFoundError:
        return []
    except (ValueError, OSError):
        print("Leaderboard file is unreadable - treating it as empty.")
        return []
    return [e for e in data if isinstance(e, dict) and {"name", "escape_time", "date"} <= e.keys()]


def add(name, escape_time):
    entries = load()
    entries.append({"name": name, "escape_time": escape_time,
                    "date": datetime.now().strftime("%d-%m-%Y")})
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as handle:
            json.dump(entries, handle, indent=2)
    except OSError:
        print("Could not save the score.")


def top(count=5):
    return sorted(load(), key=lambda e: e["escape_time"])[:count]
