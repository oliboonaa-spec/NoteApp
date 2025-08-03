# storage.py

import json
import os

NOTES_FILE = "notes_data.json"

def save_notes(notes):
    """Save the list of notes to a JSON file."""
    try:
        with open(NOTES_FILE, "w", encoding="utf-8") as f:
            json.dump(notes, f, indent=4)
    except Exception as e:
        print(f"Error saving notes: {e}")

def load_notes():
    """Load notes from a JSON file. Returns a list."""
    if not os.path.exists(NOTES_FILE):
        return []

    try:
        with open(NOTES_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading notes: {e}")
        return []
