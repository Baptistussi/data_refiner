import csv
from typing import Generator, Any

def transform_row(row):
    return {
        "department": row["department"],
        "processor": row["processor"],
        "bin": row["bin"],
        "category": row["classification"],
        "value": row["output_metric"],
        "timestamp": row["timestamp"]
    }

def read_csv(file_path) -> Generator[dict[str, Any], dict[str, Any]]:
    with open(file_path, newline="") as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader, start=1):
            context = {"file": file_path, "row": i}
            yield transform_row(row), context