from beanie import Document
from pydantic import Field
from typing import List, Dict
import secrets

from .variable_model import VariableModel
from .rule_model import RuleModel



class FuzzyConfigurationModel(Document):
    name: str = Field(..., min_length=1, max_length=32, pattern="^[a-zA-Z0-9_]+$", description="Configuration name")
    second_name: str = Field(..., min_length=1, max_length=32)
    key: str = Field(default=None, max_length=32, description="Unique API key for accessing this configuration")
    variables: Dict[str, Dict[str, VariableModel]] = Field(default_factory=lambda: {"input": {}, "output": {}}, description="Variables configuration")
    rules: List[RuleModel] = Field(default_factory=list, description="Fuzzy logic rules")

    class Settings:
        name = "fis_configs"
        use_state_management = True
        indexes = [
            "key"
        ]
    
    @classmethod
    async def generate_unique_key(cls) -> str:
        while True:
            key = secrets.token_urlsafe(24)
            existing = await cls.find_one({"key": key})
            if not existing:
                return key

    async def regenerate_key(self) -> str:
        new_key = await self.generate_unique_key()
        self.key = new_key
        await self.save()
        return new_key
