# Add one entry (when, who, why) to a chain-of-custody log.
# Usage: python custody_log.py <who> "<why>" <log.csv>

from pathlib import Path
import csv, argparse
from datetime import datetime

parser = argparse.ArgumentParser(description="Add one entry to the custody log")
parser.add_argument("who")
parser.add_argument("why")
parser.add_argument("log")
args = parser.parse_args()

who = args.who
why = args.why
when = datetime.now().isoformat(timespec="seconds")

log_path = Path(args.log)
is_new = not log_path.exists()   # check BEFORE open, because "a" creates the file

# "a" = append: add to the end, never erase old entries
with open(log_path, "a", newline="") as f:
    writer = csv.writer(f)
    if is_new:
        writer.writerow(["when", "who", "why"])
    writer.writerow([when, who, why])

print("Logged!")