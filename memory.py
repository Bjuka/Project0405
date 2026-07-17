import json
import os


class Memory:
    def __init__(self, filename="memory.json"):
        self.filename = filename

        if not os.path.exists(self.filename):
            with open(self.filename, "w", encoding="utf-8") as f:
                json.dump({}, f, indent=4)

        self._load()

    def _load(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                self.data = json.load(f)
        except Exception:
            self.data = {}

    def _save(self):
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(self.data, f, indent=4)

    # ----------------------------
    # Store
    # ----------------------------
    def remember(self, key, value):
        self.data[key] = value
        self._save()

        return {
            "status": "success",
            "message": f"Remembered '{key}'."
        }

    # ----------------------------
    # Retrieve
    # ----------------------------
    def recall(self, key):
        if key in self.data:
            return {
                "status": "success",
                "key": key,
                "value": self.data[key]
            }

        return {
            "status": "error",
            "message": f"No memory found for '{key}'."
        }

    # ----------------------------
    # Delete
    # ----------------------------
    def forget(self, key):
        if key in self.data:
            del self.data[key]
            self._save()

            return {
                "status": "success",
                "message": f"Forgot '{key}'."
            }

        return {
            "status": "error",
            "message": f"No memory found for '{key}'."
        }

    # ----------------------------
    # Show everything
    # ----------------------------
    def list_memories(self):
        return {
            "status": "success",
            "count": len(self.data),
            "memories": self.data
        }

    # ----------------------------
    # Clear all
    # ----------------------------
    def clear(self):
        self.data = {}
        self._save()

        return {
            "status": "success",
            "message": "All memories cleared."
        }