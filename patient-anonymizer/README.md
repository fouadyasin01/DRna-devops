# Patient Data Anonymizer

## Overview

This project implements a production-ready patient data anonymization
tool aligned with HIPAA Safe Harbor de-identification principles.

The script anonymizes sensitive patient identifiers using deterministic
SHA-256 hashing while preserving data structure and relationships across
records.

It supports CSV and JSON input formats and outputs anonymized data in
CSV format.

------------------------------------------------------------------------

## Features

-   Anonymizes PHI fields: `name`, `ssn`, `address`, `phone`
-   Preserves relationships using deterministic hashing
-   Supports CSV and JSON input
-   Streaming row-by-row processing
-   Handles missing or malformed data safely
-   Processes 10,000+ records efficiently
-   Configuration-driven anonymization rules
-   Includes automated tests with coverage reporting

------------------------------------------------------------------------

## Project Structure

    patient-anonymizer/
    │
    ├── anonymize_patient_data.py
    ├── config.json
    ├── requirements.txt
    ├── README.md
    │
    ├── data/
    │   ├── patients.csv
    │   └── anonymized.csv
    │
    └── tests/
        └── test_anonymizer.py

------------------------------------------------------------------------

## Environment Setup

### 1. Create a Virtual Environment

``` bash
python3 -m venv venv
```

### 2. Activate the Virtual Environment

Linux / macOS:

``` bash
source venv/bin/activate
```

Windows:

``` bash
venv\Scripts\activate
```

### 3. Install Dependencies

``` bash
pip install -r requirements.txt
```

------------------------------------------------------------------------

## Usage

### CSV Input

``` bash
python anonymize_patient_data.py data/patients.csv data/anonymized.csv config.json
```

### JSON Input

``` bash
python anonymize_patient_data.py data/patients.json data/anonymized.csv config.json
```

------------------------------------------------------------------------

## Testing

Run unit tests:

``` bash
pytest
```

Run tests with coverage:

``` bash
pytest --cov=anonymize_patient_data --cov-report=term-missing
```

Generate HTML coverage report:

``` bash
pytest --cov=anonymize_patient_data --cov-report=html
```

Open:

    htmlcov/index.html

------------------------------------------------------------------------

## Test Coverage

The project maintains over **80% test coverage**.

### Overall Coverage

![Screenshot_20-2-2026_141820_wsl localhost](https://github.com/user-attachments/assets/c20e5c1d-633b-47e2-bedc-e0e69115e0ce)

### Function-Level Coverage

![Screenshot_20-2-2026_141848_wsl localhost](https://github.com/user-attachments/assets/0910c5f9-23cd-4375-aa99-7b3c7449e78d)

You can generate these reports locally using:

``` bash
pytest --cov=anonymize_patient_data --cov-report=html
```

------------------------------------------------------------------------

## Security Approach

The script uses Python's `hashlib`:

``` python
hashlib.sha256(value.encode("utf-8")).hexdigest()
```

The hash is truncated to 16 hexadecimal characters (64-bit) for
readability and performance balance.

In enterprise environments, full-length hashes or HMAC with a secret key
would be recommended.

------------------------------------------------------------------------

## Conclusion

This project demonstrates a secure, scalable, and production-aligned
anonymization workflow suitable for healthcare data processing
environments.

