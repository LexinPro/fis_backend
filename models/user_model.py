from beanie import Document
from pydantic import Field, EmailStr
from typing import List, Any


class UserModel(Document):
    email: EmailStr = Field(..., description="Email address for user account")
    password: str = Field(..., min_length=8, max_length=64, description="Secure password")
    username: str = Field(..., min_length=1, max_length=32, description="Username")
    fis_ids: List[Any] = Field(     # Any = ObjectId
        default_factory=list,
        description="Array of fuzzy logic configuration IDs",
        examples=[str("507f1f77bcf86cd799439012")]
    )

    class Settings:
        name = "users"
        use_state_management = True
