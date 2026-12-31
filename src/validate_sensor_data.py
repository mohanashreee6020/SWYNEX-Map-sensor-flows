#!/usr/bin/env python3
"""Validate and normalize the supplied practice sensor readings."""
import argparse
import csv
from datetime import datetime
from pathlib import Path

REQUIRED = ["timestamp", "sensor_id", "watts", "voltage", "status"]
ALLOWED_STATUS = {"open", "pending", "closed"}

def validate_rows(rows):
    valid, errors = [], []
    for line_no, row in enumerate(rows, start=2):
        problems = []
        if any(row.get(k) is None or str(row.get(k)).strip() == "" for k in REQUIRED):
            problems.append("missing required field")
        try:
            datetime.fromisoformat(str(row.get("timestamp", "")).replace("Z", "+00:00"))
        except ValueError:
            problems.append("invalid timestamp")
        try:
            watts = float(row.get("watts", ""))
            if watts < 0:
                problems.append("watts must be >= 0")
        except (TypeError, ValueError):
            problems.append("watts must be numeric")
        try:
            voltage = float(row.get("voltage", ""))
            if voltage <= 0:
                problems.append("voltage must be > 0")
        except (TypeError, ValueError):
            problems.append("voltage must be numeric")
        if str(row.get("status", "")).strip() not in ALLOWED_STATUS:
            problems.append("status must be open, pending, or closed")
        if problems:
            errors.append({"line": line_no, "errors": "; ".join(problems)})
        else:
            valid.append({
                "timestamp": str(row["timestamp"]).strip(),
                "sensor_id": str(row["sensor_id"]).strip(),
                "watts": float(row["watts"]),
                "voltage": float(row["voltage"]),
                "status": str(row["status"]).strip()
            })
    return valid, errors

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input_csv", nargs="?", default="practice-data.csv")
    parser.add_argument("--output", default="validated-data.csv")
    args = parser.parse_args()
    with open(args.input_csv, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    valid, errors = validate_rows(rows)
    if not rows:
        raise SystemExit("Input CSV is empty or has no data rows.")
    with open(args.output, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=REQUIRED)
        writer.writeheader()
        writer.writerows(valid)
    with open("validation-errors.csv", "w", newline="", encoding="utf-8") as f:
        fields = ["line", "errors"]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(errors)
    print(f"Input rows: {len(rows)}")
    print(f"Valid rows: {len(valid)}")
    print(f"Rejected rows: {len(errors)}")
    print(f"Output: {args.output}")
    print("Error log: validation-errors.csv")

if __name__ == "__main__":
    main()
