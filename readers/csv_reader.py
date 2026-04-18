import csv
from typing import Generator, Any


def transform_row(row):
    return {
        "department": row.get("department"),
        "processor": row.get("processor"),
        "bin": row.get("bin"),
        "category": row.get("classification"),
        "value": row.get("output_metric"),
        "timestamp": row.get("timestamp")
    }

def read_csv(file_path) -> Generator[dict[str, Any], dict[str, Any]]:
    with open(file_path, "r", newline="") as f:
        reader = csv.DictReader(f)
        for line_number, row in enumerate(reader, start=1):
            context = {"file": file_path, "row": line_number}
            yield transform_row(row), context