from fastapi import APIRouter, HTTPException, status
from datetime import datetime
from bson import ObjectId

from app.schemas.document import DocumentCreate
from app.db.mongo import documents_collection
from app.services.cache_service import (
    generate_hash,
    get_cached_summary,
)
from app.services.rate_limit_service import (
    check_rate_limit,
    increment,
)
from app.models.document import document_model

router = APIRouter()


@router.post("/documents", status_code=status.HTTP_201_CREATED)
async def create_document(payload: DocumentCreate):

    # -------- CONTENT HASH --------
    content_hash = generate_hash(payload.content)

    # -------- CACHE CHECK --------
    cached = await get_cached_summary(payload.user_id, content_hash)
    if cached:
        return {
            "document_id": None,  # cached result (no new job)
            "status": "completed",
            "summary": cached,
        }

    # -------- RATE LIMIT --------
    if not await check_rate_limit(payload.user_id):
        raise HTTPException(
            status_code=429,
            detail="Too many active documents",
        )

    # -------- DOCUMENT MODEL --------
    doc = document_model({
        **payload.model_dump(),
        "content_hash": content_hash,
        "status": "queued",
        "summary": None,
        "created_at": datetime.utcnow(),
    })

    result = await documents_collection.insert_one(doc)

    # -------- ACTIVE JOB COUNT --------
    await increment(payload.user_id)

    return {
        "document_id": str(result.inserted_id),
        "status": "queued",
    }