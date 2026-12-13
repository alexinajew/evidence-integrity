import hashlib
import csv, os

folder = r"D:\Self-Project\dfir\warmups"

def hash_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:      # blank 1
        data = f.read()
    h.update(data)
    return h.hexdigest()             # blank 2

with open(r"D:\Self-Project\dfir\hashes.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["path", "sha256"])
    for root, dirs, files in os.walk(folder):
        for name in files:
            path = os.path.join(root, name)  # gap 1: full path
            digest = hash_file(path)                # gap 2: call hash_file
            writer.writerow([path, digest])             # gap 3: one row


