from app.db.mongo import documents_collection


async def create_indexes():
    # User + status index
    await documents_collection.create_index(
        [("user_id", 1), ("status", 1)],
        name="user_status_idx",
    )

    # Content hash index (for caching/dedup)
    await documents_collection.create_index(
        [("user_id", 1), ("content_hash", 1)],
        name="content_hash_idx",
    )

    # Created time index (pagination + sorting)
    await documents_collection.create_index(
        [("created_at", -1)],
        name="created_at_idx",
    )