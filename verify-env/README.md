# Environment Verification Script

## Overview

This project implements a Python-based environment verification tool
designed to validate the availability of essential DevOps tools.

The script checks required tools, provides colored terminal output,
supports JSON output for automation, and includes unit tests with over
80% code coverage.

It is suitable for local development validation and CI/CD integration.

------------------------------------------------------------------------

## Features

-   Checks required DevOps tools: docker, git, kubectl, terraform,
    ansible, helm
-   Colored terminal output (green = FOUND, red = MISSING)
-   CLI support with argparse
-   Verbose mode (`--verbose`)
-   JSON output mode (`--json-output`) for automation
-   Proper exit codes (0 = success, 1 = failure)
-   Unit tests with over 80% coverage
-   Automation-friendly design

------------------------------------------------------------------------

## Project Structure

    verify-env/
    │
    ├── verify_env.py
    ├── requirements.txt
    ├── README.md
    │
    └── tests/
        └── test_verify_env.py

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

### Basic Run

``` bash
python3 verify_env.py
```

Example output:

    docker: MISSING
    git: FOUND
    kubectl: MISSING
    terraform: FOUND
    helm: MISSING
    ansible: MISSING

### Colored Output

The script uses colored terminal output for clarity:

-   Green → Tool is FOUND
-   Red → Tool is MISSING

Color support is implemented using `colorama`.

------------------------------------------------------------------------

### Verbose Mode

``` bash
python3 verify_env.py --verbose
```

Example output:

    Checking docker... result: MISSING
    Checking git... result: FOUND
    Checking kubectl... result: MISSING
    Checking terraform... result: FOUND
    Checking helm... result: MISSING
    Checking ansible... result: MISSING

------------------------------------------------------------------------

### JSON Output Mode

``` bash
python3 verify_env.py --json-output
```

Example output:

``` json
{
  "docker": "MISSING",
  "git": "FOUND",
  "kubectl": "MISSING",
  "terraform": "FOUND",
  "helm": "MISSING",
  "ansible": "MISSING"
}
```

JSON mode disables colored output and returns structured data suitable
for automation and CI pipelines.

------------------------------------------------------------------------

## Exit Codes

-   0 → All required tools are found
-   1 → One or more required tools are missing

This allows integration into CI/CD workflows and automated validation
scripts.

------------------------------------------------------------------------

## Testing

Run unit tests:

``` bash
pytest
```

Run tests with coverage:

``` bash
pytest --cov=verify_env --cov-report=term-missing
```

Generate HTML coverage report:

``` bash
pytest --cov=verify_env --cov-report=html
```

Open:

    htmlcov/index.html

------------------------------------------------------------------------

## Test Coverage

The project maintains over **80% test coverage**.

### Overall Coverage

![cov](https://github.com/user-attachments/assets/4b4f7c38-8489-4164-a74a-49e1e0088bd0)

### Function-Level Coverage

![cov-fun](https://github.com/user-attachments/assets/64f49c7d-195f-4d37-9727-72e700b0b8d8)

You can generate these reports locally using:

``` bash
pytest --cov=verify_env --cov-report=html
```

------------------------------------------------------------------------

## Conclusion

This project demonstrates clean CLI design, structured tool detection
logic, proper exit code handling, automation support via JSON output,
and strong testing practices suitable for DevOps workflows.

