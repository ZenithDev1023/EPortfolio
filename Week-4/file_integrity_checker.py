# Section 1: File Integrity Checker

import hashlib
import csv
import os

hashes = "hashes.csv"
files_dir = "files"

for files in (files_dir,):
    print("Checking file integrity")
    for file in os.listdir(files):
        if file.startswith("."):
            continue

        path = os.path.join(files, file)
        
        with open(path, "rb") as fh:
            file_hash = hashlib.sha256(fh.read()).hexdigest()

        with open(hashes, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([file, file_hash])
    
        print(f"{file}: {file_hash}")