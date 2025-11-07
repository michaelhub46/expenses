from motor.motor_asyncio import AsyncIOMotorClient
from app.config import settings


class MongoDB:
    client: AsyncIOMotorClient = None
    
    
mongodb = MongoDB()


async def connect_to_mongo():
    """Create database connection."""
    mongodb.client = AsyncIOMotorClient(settings.mongodb_uri)
    print("Connected to MongoDB")


async def close_mongo_connection():
    """Close database connection."""
    mongodb.client.close()
    print("Closed MongoDB connection")


def get_database():
    """Get database instance."""
    return mongodb.client[settings.database_name]


def get_spend_collection():
    """Get spend collection instance."""
    db = get_database()
    return db[settings.spend_collection]


def get_vendor_collection():
    """Get vendor collection instance."""
    db = get_database()
    return db[settings.vendor_collection]
