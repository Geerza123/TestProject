import hashlib
from app.db.redis import redis_client
from app.core.settings import settings


def generate_hash(content: str):
    return hashlib.sha256(content.encode()).hexdigest()


async def get_cached_summary(user_id, content_hash):
    return await redis_client.get(f"cache:{user_id}:{content_hash}")


async def set_cache(user_id, content_hash, summary):
    await redis_client.setex(
        f"cache:{user_id}:{content_hash}",
        settings.cache_ttl,
        summary,
    )