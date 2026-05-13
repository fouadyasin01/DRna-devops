from app.services.dedup import (
    is_duplicate
)


def test_dedup_returns_false_when_redis_unavailable():

    result = is_duplicate(
        "test-fingerprint"
    )

    assert result is False
