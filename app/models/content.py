from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class Content(BaseModel):
    user_id: str
    title: str
    content: str
    content_hash: str
    status: str = "queued"
    summary: Optional[str] = None
    created_at: datetime = datetime.utcnow()