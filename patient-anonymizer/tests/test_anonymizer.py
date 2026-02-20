import sys
import os
import csv
import json

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


from anonymize_patient_data import secure_hash, anonymize_row, anonymize_file


def test_hash_consistency():
    assert secure_hash("John Doe") == secure_hash("John Doe")


def test_hash_difference():
    assert secure_hash("John Doe") != secure_hash("Jane Smith")


def test_empty_string():
    assert secure_hash("") == ""


def test_none_value():
    assert secure_hash(None) is None


def test_hash_length():
    result = secure_hash("John Doe")
    assert len(result) == 16


def test_anonymize_row_hashing():
    config = {
        "fields": {
            "name": {"action": "hash"},
            "ssn": {"action": "hash"}
        }
    }

    row = {
        "name": "John Doe",
        "ssn": "123-45-6789",
        "diagnosis": "Diabetes"
    }

    anonymized = anonymize_row(row.copy(), config)

    assert anonymized["name"] != "John Doe"
    assert anonymized["ssn"] != "123-45-6789"
    assert anonymized["diagnosis"] == "Diabetes"


def test_relationship_preservation():
    config = {
        "fields": {
            "name": {"action": "hash"}
        }
    }

    row1 = {"name": "John Doe"}
    row2 = {"name": "John Doe"}

    anon1 = anonymize_row(row1.copy(), config)
    anon2 = anonymize_row(row2.copy(), config)

    assert anon1["name"] == anon2["name"]



def test_full_anonymization_flow(tmp_path):
    # Create temporary input CSV
    input_file = tmp_path / "input.csv"
    output_file = tmp_path / "output.csv"
    config_file = tmp_path / "config.json"

    # Write test CSV
    with open(input_file, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "ssn", "diagnosis"])
        writer.writeheader()
        writer.writerow({"name": "John Doe", "ssn": "123", "diagnosis": "Flu"})

    # Write config
    config = {
        "fields": {
            "name": {"action": "hash"},
            "ssn": {"action": "hash"}
        }
    }

    with open(config_file, "w") as f:
        json.dump(config, f)

    # Run anonymization
    anonymize_file(str(input_file), str(output_file), str(config_file))

    # Validate output
    with open(output_file, newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    assert rows[0]["name"] != "John Doe"
    assert rows[0]["ssn"] != "123"
    assert rows[0]["diagnosis"] == "Flu"

def test_json_input_flow(tmp_path):
    input_file = tmp_path / "input.json"
    output_file = tmp_path / "output.csv"
    config_file = tmp_path / "config.json"

    data = {
        "patients": [
            {"name": "John Doe", "ssn": "123", "diagnosis": "Flu"}
        ]
    }

    with open(input_file, "w") as f:
        json.dump(data, f)

    config = {
        "fields": {
            "name": {"action": "hash"},
            "ssn": {"action": "hash"}
        }
    }

    with open(config_file, "w") as f:
        json.dump(config, f)

    anonymize_file(str(input_file), str(output_file), str(config_file))

    with open(output_file, newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    assert rows[0]["name"] != "John Doe"

