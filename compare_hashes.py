# Compare two hash CSVs and print ADDED / CHANGED / DELETED files.
# Usage: python compare_hashes.py <baseline.csv> <new.csv>   (baseline first)

import csv
import argparse

# MACHINE 1: turns a CSV file into a dict
def load_hashes(filename):
    hashes = {}
    with open(filename, newline="") as f:
        for row in csv.DictReader(f):
            hashes[row["path"]] = row["sha256"]
    return hashes

# MACHINE 2: finds the differences between two dicts
def compare(old, new):
    for path in new:
        if path not in old:
            print("ADDED:", path)
        elif old[path] != new[path]:
            print("CHANGED:", path)

    for path in old:
        if path not in new:
            print("DELETED:", path)

# USE THE MACHINES
parser = argparse.ArgumentParser(description="Compare two hash CSV files")
parser.add_argument("old")
parser.add_argument("new")
args = parser.parse_args()

old = load_hashes(args.old)
new = load_hashes(args.new)
compare(old, new)
