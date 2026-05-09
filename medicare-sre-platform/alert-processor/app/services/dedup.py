import redis


redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

DEDUP_TTL_SECONDS = 300


def is_duplicate(fingerprint: str) -> bool:

    key = f"alert:{fingerprint}"

    if redis_client.exists(key):

        return True

    redis_client.setex(
        key,
        DEDUP_TTL_SECONDS,
        "seen"
    )

    return False
