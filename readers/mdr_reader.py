import json
from typing import Generator, Any


def get_header(data):
    return {
        "department": data.get("department"),
        "processor": data.get("processor"),
        "timestamp": data.get("timestamp")
    }

def transform_entry(entry):
    return {
        "bin": entry.get("bin"),
        "category": entry.get("category"),
        "value": entry.get("value"),
    }

def read_mdr(file_path) -> Generator[dict[str, Any], dict[str, Any]]:
    with open(file_path, "r") as f:
        json_data = json.load(f)

        header = get_header(json_data)
        for line_number, entry in enumerate(json_data.get("entries", []), start=1):
            context = {
                "file": file_path,
                "row": line_number,
            }
            merged_entry = {**header, **transform_entry(entry)}  # merge entry and header
            yield merged_entry, context
