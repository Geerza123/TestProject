# app/db/redis.py
import redis.asyncio as redis
from app.core.settings import settings

# Initialize Redis client
redis_client = redis.from_url(settings.redis_url, decode_responses=True)

# ---------------------------
# Initialize Redis on startup
# ---------------------------
async def init_redis():
    try:
        pong = await redis_client.ping()
        if pong:
            print("✅ Redis connected successfully")
    except Exception as e:
        print(f"⚠️ Redis connection failed: {e}")

# ---------------------------
# Close Redis on shutdown
# ---------------------------
async def close_redis():
    try:
        await redis_client.close()
        await redis_client.connection_pool.disconnect()
        print("✅ Redis connection closed")
    except Exception as e:
        print(f"⚠️ Redis closing failed: {e}")