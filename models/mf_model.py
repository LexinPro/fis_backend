from pydantic import Field, BaseModel
from typing import List, Optional


class MembershipFunctionModel(BaseModel):
    type: Optional[str] = Field(None, description="Type of membership function")
    params: Optional[List[float]] = Field(None, description="Parameters for membership function")
