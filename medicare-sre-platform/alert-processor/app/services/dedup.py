import redis


try:

    redis_client = redis.Redis(
        host="localhost",
        port=6379,
        decode_responses=True
    )

    redis_client.ping()

    REDIS_AVAILABLE = True

    print("Redis connection established")

except Exception as e:

    REDIS_AVAILABLE = False

    print(f"Redis unavailable: {e}")


DEDUP_TTL_SECONDS = 300


def is_duplicate(fingerprint: str) -> bool:

    if not REDIS_AVAILABLE:

        print(
            "Redis unavailable, skipping deduplication"
        )

        return False

    try:

        key = f"alert:{fingerprint}"

        if redis_client.exists(key):

            return True

        redis_client.setex(
            key,
            DEDUP_TTL_SECONDS,
            "seen"
        )

        return False

    except Exception as e:

        print(
            f"Deduplication failed: {e}"
        )

        return False
