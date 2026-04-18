from typing import Generator, Any

        
def parse_key_value(token: str):
    """
    Parses 'key:value' into (key, value).
    Keeps it tolerant to malformed input.
    """
    if ":" not in token:
        return None, None
    key, value = token.split(":", 1)
    return key.strip(), value.strip()

def read_header_line(header, line):
    key, value = parse_key_value(line)
    if key:
        header[key] = value

def read_body_line(line):
    record = {}

    pairs = line.split("|")
    for pair in pairs:
        key, value = parse_key_value(pair)
        if key:
            record[key] = value

def transform_entry(entry):
    return {
        "department": entry.get("DEPARTMENT"),
        "processor": entry.get("PROCESSOR"),
        "bin": entry.get("BIN"),
        "category": entry.get("TYPE"),
        "value": entry.get("READING"),
        "timestamp": entry.get("TIMESTAMP")
    }


def read_txt(file_path) -> Generator[dict[str, Any], dict[str, Any]]:
    header = {}
    in_header = True

    with open(file_path, "r") as f:
        for line_number, raw_line in enumerate(f, start=1):
            line = raw_line.strip()

            # skip empty lines
            if not line:
                continue

            # separator between header and body
            if line == "---":
                in_header = False
                continue

            if in_header:
                read_header_line(header, line)
                continue
            else:
                entry = read_body_line(line)
                merged_entry = {**header, **entry}  # merge entry and header

                context = {
                    "file": file_path,
                    "row": line_number,
                }            

                yield transform_entry(merged_entry), context