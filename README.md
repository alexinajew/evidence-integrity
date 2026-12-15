# evidence-integrity

A small Python tool that helps an investigator prove evidence has not been changed.

It can:

- Hash every file in a folder (SHA-256) and save the results as a CSV baseline
- Compare a new scan to the baseline and flag files that were added, changed, or deleted
- Record who handled the evidence, when, and why in a chain-of-custody log

## Why it matters

In digital forensics, evidence is only useful if you can prove it is the same as when it was collected.

- **Hashing** gives every file a fingerprint. If even one byte changes, the SHA-256 hash changes.
- **Chain of custody** shows every person who touched the evidence. A gap in the log means you cannot prove nobody changed it.

## How to use

Requires Python 3. No extra packages needed.

### 1. Take a baseline

```powershell
python hash_files.py <folder> <output.csv>
```

Example:

```powershell
python hash_files.py E:\case-042\usb_copy reports\case-042_day1.csv
```

Output:

```
Done! Saved to reports\case-042_day1.csv
```

`case-042_day1.csv`:

```
path,sha256
E:\case-042\usb_copy\invoice.txt,a831ebf128590a87ecabe41b18662f404793664af62b3be005f9909c3da0a851
E:\case-042\usb_copy\notes.txt,fdf45be8b1b601a6936c0bc0e30f71ed4e9b0b55c3a89651aa349429f22fa4a5
E:\case-042\usb_copy\photo_list.txt,74bc3788fda64d55bd179bd59e399a03ebaad45a17dbf85df38125380b7199fe
```

### 2. Compare a new scan to the baseline

Run `hash_files.py` again to make a new CSV, then:

```powershell
python compare_hashes.py <baseline.csv> <new.csv>
```

Example:

```powershell
python compare_hashes.py reports\case-042_day1.csv reports\case-042_day5.csv
```

The baseline goes first. Output lists files that were ADDED, CHANGED, or DELETED.

Both scans must use the same folder path style, or every file will look added and deleted.

Output (between day 1 and day 5, one file was edited, one removed, one added):

```
ADDED: E:\case-042\usb_copy\new_file.txt
CHANGED: E:\case-042\usb_copy\notes.txt
DELETED: E:\case-042\usb_copy\photo_list.txt
```

### 3. Log who handled the evidence

```powershell
python custody_log.py <who> "<why>" <log.csv>
```

Example:

```powershell
python custody_log.py analyst01 "imaged suspect USB drive" reports\case-042_custody.csv
```

Each run adds one row: `when, who, why`. Old rows are never overwritten. The header is written only when the log file is new.

`case-042_custody.csv` after two entries:

```
when,who,why
2026-12-15T18:12:04,analyst01,imaged suspect USB drive
2026-12-15T18:12:10,analyst02,re-hashed evidence on day 5
```
