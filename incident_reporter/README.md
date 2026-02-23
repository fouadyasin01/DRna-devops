# Incident Reporter

A modular, installable Python CLI tool that parses log files and
generates structured Markdown incident reports.

This tool analyzes common log formats (Apache access logs and
application logs), extracts error events, and produces a professional
incident report including:

-   Summary
-   Error breakdown
-   Timeline of events
-   Root cause analysis

------------------------------------------------------------------------

## Features

-   Detects HTTP errors (4xx / 5xx) from Apache access logs
-   Detects `ERROR`, `WARNING`, and `CRITICAL` levels from application
    logs
-   Extracts timestamps from multiple formats
-   Generates structured Markdown reports
-   Provides error breakdown by type
-   Generates timeline table of events
-   Performs frequency-based root cause indication
-   Packaged as an installable CLI tool
-   97% automated test coverage

------------------------------------------------------------------------

## Project Structure

    incident_reporter/
    │
    ├── pyproject.toml
    ├── README.md
    └── incident_reporter/
        ├── __init__.py
        ├── cli.py
        ├── parser.py
        └── report.py

------------------------------------------------------------------------

## Installation (Development Mode)

``` bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

------------------------------------------------------------------------

## Usage

``` bash
incident-reporter --log-files app.log apache.log --output report.md
```

### Arguments

  Argument        Description
  --------------- ----------------------------------
  `--log-files`   One or more log files to analyze
  `--output`      Output Markdown report file

------------------------------------------------------------------------

## Supported Log Formats

### Apache Access Logs

Detects HTTP status codes \>= 400.

Example:

    127.0.0.1 - - [22/Feb/2026:23:20:10 +0000] "GET / HTTP/1.1" 500 1024

------------------------------------------------------------------------

### Application Logs

Detects:

-   ERROR
-   WARNING
-   CRITICAL

Example:

    2026-02-22 23:23:08,301 - ERROR - Database connection failed

------------------------------------------------------------------------

## Example Generated Report

Below is an example output generated from an application log file:

``` markdown
# Incident Report

## Summary
Total Errors: 5

Error Breakdown:
- WARNING: 1
- ERROR: 3
- CRITICAL: 1

## Timeline of Events

| Timestamp | Event |
|-----------|-------|
| 2026-02-22 23:23:07 | WARNING |
| 2026-02-22 23:23:08 | ERROR |
| 2026-02-22 23:23:09 | ERROR |
| 2026-02-22 23:23:10 | ERROR |
| 2026-02-22 23:23:11 | CRITICAL |

## Root Cause Analysis

Based on frequency analysis of detected events, the most recurring error type was:

ERROR (3 occurrences)
```

This output is automatically generated from parsed log events.

------------------------------------------------------------------------

## Testing & Coverage

The project includes automated unit tests using `pytest`.

Coverage is measured using:

``` bash
pytest --cov=incident_reporter --cov-report=html
```

Total coverage: **97%**

------------------------------------------------------------------------

## Architecture Design

The project follows separation of concerns:

-   CLI Layer
-   Parsing Layer
-   Reporting Layer

This modular architecture enables:

-   Independent testing
-   Easy extension to new log formats
-   Future export formats (JSON, HTML, PDF)
-   Clean packaging and distribution

------------------------------------------------------------------------

## Author

Fouad Yasin
