# app/main.py
import logging
from fastapi import FastAPI

from app.api.routes.documents import router as documents_router
from app.api.routes.health import router as health_router
from app.db.indexes import create_indexes
from app.db.redis import init_redis, close_redis

# ---------------------------
# Logger Setup
# ---------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger("document_insights_api")

# ---------------------------
# FastAPI App
# ---------------------------
app = FastAPI(title="Document Insights API")

# ---------------------------
# Routers
# ---------------------------
app.include_router(documents_router)
app.include_router(health_router)


# ---------------------------
# Startup Event
# ---------------------------
@app.on_event("startup")
async def startup_event():
    logger.info("Starting Document Insights API...")
    # Initialize Redis
    await init_redis()
    logger.info("Redis connected successfully.")

    # Create MongoDB indexes
    await create_indexes()
    logger.info("MongoDB indexes created successfully.")
    logger.info("Startup complete.")


# ---------------------------
# Shutdown Event
# ---------------------------
@app.on_event("shutdown")
async def shutdown_event():
    logger.info("Shutting down Document Insights API...")
    await close_redis()
    logger.info("Redis connection closed.")
    logger.info("Shutdown complete.")


# ---------------------------
# Root Endpoint
# ---------------------------
@app.get("/")
async def root():
    return {"message": "Document Insights API running"}

# ---------------------------
# Health Check (Optional for FastAPI)
# ---------------------------
# Already in health router:
# /health returns {"status": "ok"} for Docker healthcheck