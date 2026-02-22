"""File management utilities."""

import json
from pathlib import Path


def load_data(filepath: str) -> list:
    """Load JSON data from file."""
    path = Path(filepath)

    if not path.exists():
        return []

    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        print("Error: Corrupted JSON file.")
        return []


def save_data(filepath: str, data: list) -> None:
    """Save JSON data to file."""
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
