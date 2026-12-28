"""Match archived Android files by content without executing or uploading them."""
import argparse
import csv
import hashlib
from pathlib import Path
import re
import sys

CATALOG = Path(__file__).resolve().parents[1] / "docs/development-history/android.csv"


def digest(path):
    result = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(4 * 1024 * 1024), b""):
            result.update(chunk)
    return result.hexdigest()


def catalog():
    records = {}
    with CATALOG.open(encoding="utf-8", newline="") as stream:
        for line, row in enumerate(csv.DictReader(stream), 2):
            key = row["sha256"]
            if not re.fullmatch("[0-9a-f]{64}", key) or key in records:
                raise ValueError(f"Invalid or duplicate digest on line {line}")
            if int(row["bytes"]) < 1 or int(row["code"]) < 1 or row["track"] not in ("QA", "archive"):
                raise ValueError(f"Invalid Android metadata on line {line}")
            records[key] = row
    if not records:
        raise ValueError("Empty build catalog")
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("apk", type=Path, nargs="*", help="Local APK files to identify")
    args = parser.parse_args()
    records = catalog()
    print(f"{len(records)} distinct catalog entries")
    failed = False
    for path in args.apk:
        key = digest(path)
        row = records.get(key)
        if not row or int(row["bytes"]) != path.stat().st_size:
            print(f"Unknown file {path.name}  {key}")
            failed = True
            continue
        print(f"{row['label']}  {row['track']}  {row['version']} ({row['code']})  {key}")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
