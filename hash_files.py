import hashlib
import csv, os, argparse

# Hash every file in a folder and save path,sha256 to a CSV (the baseline).
# Usage: python hash_files.py <folder> <output.csv>

# Read the folder and output file from the command line
parser = argparse.ArgumentParser(description="Hash every file in a folder")
parser.add_argument("folder")
parser.add_argument("output") 
args = parser.parse_args()
folder = args.folder

# Return the SHA-256 fingerprint of one file
def hash_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:      
        data = f.read()
    h.update(data)
    return h.hexdigest()             

# Walk through every folder and subfolder, one CSV row per file
with open(args.output, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["path", "sha256"])
    for root, dirs, files in os.walk(folder):
        for name in files:
            path = os.path.join(root, name)  
            digest = hash_file(path)         
            writer.writerow([path, digest])  

print("Done! Saved to", args.output)
