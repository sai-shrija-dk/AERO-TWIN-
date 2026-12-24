
import csv
import sys
from pathlib import Path


def inspect_dataset(file_path):
    path = Path(file_path)

    if not path.exists():
        print(f"Dataset not found: {path}")
        return

    if path.suffix.lower() != ".csv":
        print("Please provide a CSV file.")
        return

    with path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            print("CSV file has no column headers.")
            return

        columns = reader.fieldnames
        row_count = 0
        missing = {column: 0 for column in columns}

        for row in reader:
            row_count += 1
            for column in columns:
                if not (row.get(column) or "").strip():
                    missing[column] += 1

    print("\nAeroTwin Dataset Inspection")
    print("---------------------------")
    print(f"File: {path.name}")
    print(f"Total rows: {row_count}")
    print(f"Total columns: {len(columns)}")

    print("\nColumn names:")
    for column in columns:
        print(f"- {column}")

    print("\nMissing values:")
    for column, count in missing.items():
        print(f"{column}: {count}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python src/inspect_dataset.py path/to/dataset.csv")
    else:
        inspect_dataset(sys.argv[1])
