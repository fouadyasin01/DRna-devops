from app import (
    REQUESTS_TOTAL,
    FAILED_REQUESTS,
    ACTIVE_SESSIONS,
    REQUEST_LATENCY
)


def test_metrics_exist():
    assert REQUESTS_TOTAL is not None
    assert FAILED_REQUESTS is not None
    assert ACTIVE_SESSIONS is not None
    assert REQUEST_LATENCY is not None


def test_requests_counter_increments():
    before = REQUESTS_TOTAL._value.get()
    REQUESTS_TOTAL.inc()
    after = REQUESTS_TOTAL._value.get()

    assert after == before + 1


def test_failed_requests_counter_increments():
    before = FAILED_REQUESTS._value.get()
    FAILED_REQUESTS.inc()
    after = FAILED_REQUESTS._value.get()

    assert after == before + 1


def test_active_sessions_gauge_changes():
    ACTIVE_SESSIONS.set(5)
    assert ACTIVE_SESSIONS._value.get() == 5

    ACTIVE_SESSIONS.inc()
    assert ACTIVE_SESSIONS._value.get() == 6

    ACTIVE_SESSIONS.dec()
    assert ACTIVE_SESSIONS._value.get() == 5


def test_histogram_records_observation():
    before = None

    for sample in REQUEST_LATENCY.collect()[0].samples:
        if sample.name.endswith("_count"):
            before = sample.value

    REQUEST_LATENCY.observe(0.5)

    after = None
    for sample in REQUEST_LATENCY.collect()[0].samples:
        if sample.name.endswith("_count"):
            after = sample.value

    assert after == before + 1