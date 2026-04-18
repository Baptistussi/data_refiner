import csv

def read_csv(file_path):
    with open(file_path, newline="") as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader, start=1):
            context = {"file": file_path, "row": i}
            yield row, context