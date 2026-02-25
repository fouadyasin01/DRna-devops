from incident_reporter.report import generate_report


def test_generate_report_with_events():
    events = [
        {"timestamp": "2026-02-22 23:23:08", "type": "ERROR", "message": "DB fail"},
        {"timestamp": "2026-02-22 23:23:09", "type": "ERROR", "message": "DB fail"},
        {"timestamp": "2026-02-22 23:23:10", "type": "CRITICAL", "message": "Crash"},
    ]

    report = generate_report(events)

    assert "Total Errors: 3" in report
    assert "ERROR: 2" in report
    assert "CRITICAL: 1" in report
    assert "Most frequent error: ERROR (2 occurrences)" in report


def test_generate_report_no_events():
    report = generate_report([])

    assert "Total Errors: 0" in report
    assert "No errors detected." in report
    assert "No root cause identified." in report
