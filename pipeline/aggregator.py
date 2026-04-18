import json
import os

class Aggregator:
    def __init__(self, path="aggregate.json"):
        self.path = path
        self.total = self._load()

    def _load(self):
        if not os.path.exists(self.path):
            return 0.0
        with open(self.path) as f:
            return json.load(f)["total"]

    def add(self, record):
        self.total += record.value

    def persist(self):
        tmp = self.path + ".tmp"
        with open(tmp, "w") as f:
            json.dump({"total": self.total}, f)
        os.replace(tmp, self.path)