import os
import sys

from readers.csv_reader import read_csv
from readers.mdr_reader import read_mdr
from readers.txt_reader import read_txt

from pipeline.progress import ProgressTracker
from pipeline.validator import Validator
from pipeline.aggregator import Aggregator


def get_files(data_folder_path="data"):
    # adapt paths as needed
    for root, _, files in os.walk(data_folder_path):
        for f in files:
            yield os.path.join(root, f)

def get_reader(file_path):
    if file_path.endswith(".csv"):
        return read_csv
    if file_path.endswith(".mdr"):
        return read_mdr
    if file_path.endswith(".txt"):
        return read_txt
    return None

def main():
    if len(sys.argv) < 2:
        print("Data folder not passed. Using default: ./data")
        print("To enter a data folder, do: main.py /path/to/data/folder")
        data_folder_path="./data"
    else:
        data_folder_path=sys.argv[1]
    
    progress = ProgressTracker()
    validator = Validator()
    aggregator = Aggregator()

    for file_path in get_files(data_folder_path):
        if progress.is_done(file_path):
            continue

        reader = get_reader(file_path)
        if not reader:
            continue

        try:
            for data, context in reader(file_path):
                valid_record = validator.validate(data, context)
                if valid_record:
                    aggregator.add(valid_record)

            aggregator.persist()
            progress.mark_done(file_path)

        except Exception as e:
            print(f"Error processing {file_path}: {e}")
            progress.mark_failed(file_path)

    print(f"Final total: {aggregator.total:.2f}")

if __name__ == "__main__":
    main()