# Section 2 -  Detecting Suspicious File Changes

import hashlib
import os
import csv

files_dir = "files"
hashes = "hashes.csv"

def detect_file_changes(hashes: str) -> str:
    for file in os.listdir(files_dir):

        if file.startswith("."):
            continue

        path = os.path.join(files_dir, file)
        with open(path, "rb") as fh:
            file_hash = hashlib.sha256(fh.read()).hexdigest()

        found = False
        with open(hashes, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if row and row[0] == file:
                        found = True
                        if row[1] == file_hash:
                             print(f"{file}: No changes detected.")
                       
                        else:
                            print(f"{file}: File has changed!")
                            print(f"StoredL {row[1]}")
                            print(f"Current: {file_hash}")
                        break

        if not found:
             print(f"{file}: Not in baseline (new file).")


detect_file_changes(hashes)
