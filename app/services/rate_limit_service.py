from app.db.redis import redis_client

LIMIT = 3
TTL_SECONDS = 3600  # safety reset


def _key(user_id: str) -> str:
    return f"user_active:{user_id}"


async def increment(user_id: str) -> int:
    """
    Atomically increment active job counter.
    Returns updated count.
    """
    key = _key(user_id)

    count = await redis_client.incr(key)

    # ensure counter auto-resets if worker crashes
    await redis_client.expire(key, TTL_SECONDS)

    return count


async def decrement(user_id: str):
    """
    Safely decrement counter and cleanup.
    """
    key = _key(user_id)

    count = await redis_client.decr(key)

    # prevent negative counters
    if count <= 0:
        await redis_client.delete(key)


async def check_rate_limit(user_id: str) -> bool:
    """
    Check if user can submit new job.
    """
    key = _key(user_id)

    count = await redis_client.get(key)

    if count is None:
        return True

    return int(count) < LIMIT