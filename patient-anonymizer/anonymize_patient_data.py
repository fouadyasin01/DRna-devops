#!/usr/bin/env python3

import csv
import json
import hashlib
import sys
from pathlib import Path


def secure_hash(value):
    """
    Deterministic SHA-256 hashing.
    Truncated to 16 hex characters (64-bit) for readability
    while maintaining strong collision resistance.
    """
    if not value or not isinstance(value, str):
        return value

    full_hash = hashlib.sha256(value.strip().encode("utf-8")).hexdigest()
    return full_hash[:16]


def load_data(input_file):
    """
    Load data from JSON or CSV automatically.
    JSON format must contain {"patients": [...]}
    Returns (fieldnames, rows_iterator)
    """
    path = Path(input_file)

    if path.suffix.lower() == ".json":
        with open(input_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        rows = data.get("patients", [])

        if not rows:
            return [], []

        return rows[0].keys(), rows

    elif path.suffix.lower() == ".csv":
        infile = open(input_file, newline="", encoding="utf-8")
        reader = csv.DictReader(infile)
        return reader.fieldnames, reader

    else:
        raise ValueError("Unsupported file format. Use .csv or .json")


def anonymize_row(row, config):
    """Apply anonymization rules to a single row."""

    for field, rules in config["fields"].items():

        if field not in row:
            continue

        action = rules.get("action")

        if action == "hash":
            row[field] = secure_hash(row[field])

    return row


def anonymize_file(input_file, output_file, config_file):

    # Load configuration
    with open(config_file, "r") as f:
        config = json.load(f)

    fieldnames, rows = load_data(input_file)

    if not fieldnames:
        print("No data found to process.")
        return

    with open(output_file, "w", newline="", encoding="utf-8") as outfile:

        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()

        record_count = 0

        for row in rows:
            anonymized = anonymize_row(row, config)
            writer.writerow(anonymized)
            record_count += 1

    print(f"Anonymized {record_count} records successfully.")


if __name__ == "__main__":

    if len(sys.argv) != 4:
        print("Usage: python anonymize_patient_data.py input.(csv|json) output.csv config.json")
        sys.exit(1)

    anonymize_file(sys.argv[1], sys.argv[2], sys.argv[3])

