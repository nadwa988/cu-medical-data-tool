import csv
import os
import random
import time
from datetime import datetime

OUTPUT_DIR = "test_data"
os.makedirs(OUTPUT_DIR, exist_ok=True)

VALID_HEADERS = [
    "batch_id", "timestamp", "reading1", "reading2",
    "reading3", "reading4", "reading5", "reading6",
    "reading7", "reading8", "reading9", "reading10"
]

def random_reading():
    return round(random.uniform(0.001, 9.999), 3)

def random_timestamp():
    h = random.randint(8, 17)
    m = random.randint(0, 59)
    s = random.randint(0, 59)
    return f"{h:02d}:{m:02d}:{s:02d}"

def make_filename():
    time.sleep(1)
    now = datetime.now().strftime("%Y%m%d%H%M%S")
    return f"MED_DATA_{now}.csv"

def generate_valid_file():
    filename = os.path.join(OUTPUT_DIR, make_filename())
    batch_ids = random.sample(range(1, 200), 10)
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(VALID_HEADERS)
        for batch_id in batch_ids:
            row = [batch_id, random_timestamp()]
            row += [random_reading() for _ in range(10)]
            writer.writerow(row)
    print(f"[VALID]   Generated: {filename}")


def generate_invalid_filename():
    filename = os.path.join(OUTPUT_DIR, "WRONG_NAME_20230603.csv")
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(VALID_HEADERS)
        writer.writerow([1, random_timestamp()] + [random_reading() for _ in range(10)])
    print(f"[INVALID] Generated: {filename} (wrong filename format)")


def generate_empty_file():
    filename = os.path.join(OUTPUT_DIR, make_filename())
    open(filename, "w").close()
    print(f"[INVALID] Generated: {filename} (empty file)")

def generate_misspelt_header():
    filename = os.path.join(OUTPUT_DIR, make_filename())
    bad_headers = VALID_HEADERS.copy()
    bad_headers[0] = "batch"  
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(bad_headers)
        writer.writerow([1, random_timestamp()] + [random_reading() for _ in range(10)])
    print(f"[INVALID] Generated: {filename} (misspelt header: 'batch')")


def generate_duplicate_batch_id():
    filename = os.path.join(OUTPUT_DIR, make_filename())
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(VALID_HEADERS)
        writer.writerow([55, random_timestamp()] + [random_reading() for _ in range(10)])
        writer.writerow([55, random_timestamp()] + [random_reading() for _ in range(10)])
    print(f"[INVALID] Generated: {filename} (duplicate batch_id: 55)")


def generate_missing_columns():
    filename = os.path.join(OUTPUT_DIR, make_filename())
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(VALID_HEADERS)
        writer.writerow([1, random_timestamp()])  
    print(f"[INVALID] Generated: {filename} (missing columns on row)")


def generate_invalid_reading_value():
    filename = os.path.join(OUTPUT_DIR, make_filename())
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(VALID_HEADERS)
        row = [1, random_timestamp(), 10.5]  
        row += [random_reading() for _ in range(9)]
        writer.writerow(row)
    print(f"[INVALID] Generated: {filename} (invalid reading value: 10.5)")


if __name__ == "__main__":
    print("=" * 50)
    print("  CU Medical Data — Test Data Generator")
    print("=" * 50)
    print()
    print("Generating valid files...")
    for _ in range(3):
        generate_valid_file()

    print()
    print("Generating invalid files...")
    generate_invalid_filename()
    generate_empty_file()
    generate_misspelt_header()
    generate_duplicate_batch_id()
    generate_missing_columns()
    generate_invalid_reading_value()

    print()
    print("=" * 50)
    print(f"Done. Files saved to: {OUTPUT_DIR}/")
    print("=" * 50)
