from pydantic import ValidationError
from models.record import ArturicRecord

class Validator:
    def __init__(self, error_path="errors.jsonl"):
        self.error_path = error_path

    def validate(self, data: dict, context: dict):
        try:
            record = ArturicRecord(**data)
            return record
        except ValidationError as e:
            self._log_errors(e, data, context)
            return None

    def _log_errors(self, error: ValidationError, data: dict, context: dict):
        with open(self.error_path, "a") as f:
            for err in error.errors():
                entry = {
                    "file": context.get("file"),
                    "row": context.get("row"),
                    "field": ".".join(str(x) for x in err["loc"]),
                    "message": err["msg"],
                    "type": err["type"],
                    "input": data,
                }
                f.write(f"{entry}\n")  # JSONL style (one per line)