import tempfile
from incident_reporter.parser import parse_log


def test_detects_error_levels():
    log_content = """\
2026-02-22 23:23:07 - WARNING - High memory usage
2026-02-22 23:23:08 - ERROR - Database failure
2026-02-22 23:23:09 - CRITICAL - Service crashed
"""

    with tempfile.NamedTemporaryFile(mode="w+", delete=False) as tmp:
        tmp.write(log_content)
        tmp.flush()
        events = parse_log(tmp.name)

    assert len(events) == 3
    assert events[0]["type"] == "WARNING"
    assert events[1]["type"] == "ERROR"
    assert events[2]["type"] == "CRITICAL"


def test_detects_http_errors():
    log_content = """\
127.0.0.1 - - [22/Feb/2026:23:20:10 +0000] "GET / HTTP/1.1" 500 1024
127.0.0.1 - - [22/Feb/2026:23:20:11 +0000] "GET / HTTP/1.1" 200 1024
"""

    with tempfile.NamedTemporaryFile(mode="w+", delete=False) as tmp:
        tmp.write(log_content)
        tmp.flush()
        events = parse_log(tmp.name)

    assert len(events) == 1
    assert events[0]["type"] == "HTTP 500"


def test_empty_log():
    with tempfile.NamedTemporaryFile(mode="w+", delete=False) as tmp:
        events = parse_log(tmp.name)

    assert events == []
