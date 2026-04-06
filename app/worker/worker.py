import asyncio
import random
import logging
from pymongo import ReturnDocument

from app.db.mongo import documents_collection
from app.services.rate_limit_service import decrement
from app.services.cache_service import set_cache

logger = logging.getLogger(__name__)


async def process_jobs():
    logger.info("Worker started")

    while True:
        job = await documents_collection.find_one_and_update(
            {"status": "queued"},
            {"$set": {"status": "processing"}},
            sort=[("created_at", 1)],
            return_document=ReturnDocument.AFTER,
        )

        if not job:
            await asyncio.sleep(2)
            continue

        job_id = job["_id"]
        user_id = job["user_id"]

        try:
            logger.info(f"Processing job {job_id}")

            # simulate AI work
            await asyncio.sleep(random.randint(10, 30))

            # simulate failure
            if random.random() < 0.1:
                raise RuntimeError("Simulated processing failure")

            summary = f"Summary of: {job['title']}"

            await documents_collection.update_one(
                {"_id": job_id},
                {"$set": {"status": "completed", "summary": summary}},
            )

            await set_cache(user_id, job["content_hash"], summary)

            logger.info(f"Job completed {job_id}")

        except Exception as e:
            logger.error(f"Job failed {job_id}", exc_info=True)

            await documents_collection.update_one(
                {"_id": job_id},
                {"$set": {"status": "failed"}},
            )

        finally:
            # always decrement active job counter
            await decrement(user_id)