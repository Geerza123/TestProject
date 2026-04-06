from fastapi import APIRouter
from app.db.mongo import db
from app.db.redis import redis_client

router = APIRouter()

@router.get("/health")
async def health_check():
    health_status = {
        "status": "ok",
        "services": {}
    }

    # MongoDB check
    try:
        await db.command("ping")
        health_status["services"]["mongodb"] = "up"
    except Exception as e:
        health_status["services"]["mongodb"] = str(e)
        health_status["status"] = "degraded"

    # Redis check
    try:
        await redis_client.ping()
        health_status["services"]["redis"] = "up"
    except Exception as e:
        health_status["services"]["redis"] = str(e)
        health_status["status"] = "degraded"

    return health_status