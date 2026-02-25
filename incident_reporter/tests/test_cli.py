import sys
import tempfile
from pathlib import Path

from incident_reporter.cli import main


def test_cli_generates_report(monkeypatch):
    log_content = """\
2026-02-22 23:23:08 - ERROR - Database failure
"""

    with tempfile.NamedTemporaryFile(mode="w+", delete=False) as tmp_log:
        tmp_log.write(log_content)
        tmp_log.flush()

        with tempfile.NamedTemporaryFile(mode="w+", delete=False) as tmp_output:
            output_path = tmp_output.name

    # Simulate CLI arguments
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "incident-reporter",
            "--log-files",
            tmp_log.name,
            "--output",
            output_path,
        ],
    )

    main()

    # Verify output file was created and contains expected content
    content = Path(output_path).read_text()

    assert "Incident Report" in content
    assert "Total Errors: 1" in content
