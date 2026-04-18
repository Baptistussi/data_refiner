import json
import os

class ProgressTracker:
    def __init__(self, path="progress.json"):
        self.path = path
        self.data = self._load()

    def _load(self):
        if not os.path.exists(self.path):
            return {"files": {}}
        with open(self.path) as f:
            return json.load(f)

    def is_done(self, file_path):
        return self.data["files"].get(file_path) == "done"

    def mark_done(self, file_path):
        self.data["files"][file_path] = "done"
        self._save()

    def mark_failed(self, file_path):
        self.data["files"][file_path] = "failed"
        self._save()

    def _save(self):
        tmp = self.path + ".tmp"
        with open(tmp, "w") as f:
            json.dump(self.data, f, indent=2)
        os.replace(tmp, self.path)  # atomic write