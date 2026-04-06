from motor.motor_asyncio import AsyncIOMotorClient
from app.core.settings import settings

client = AsyncIOMotorClient(settings.mongodb_url)
db = client[settings.db_name]

documents_collection = db["documents"]