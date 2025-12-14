from beanie import init_beanie
from motor.motor_asyncio import AsyncIOMotorClient
from models import UserModel, FuzzyConfigurationModel

async def init_database():
    """
    Инициализация подключения к MongoDB
    """
    # Подключение к MongoDB
    client = AsyncIOMotorClient("mongodb://localhost:27017")
    
    # Инициализация Beanie с моделями
    await init_beanie(
        database=client.fis,  # название базы данных
        document_models=[
            UserModel,
            FuzzyConfigurationModel
        ]
    )
    
    print("✅ MongoDB connected successfully")
    return client