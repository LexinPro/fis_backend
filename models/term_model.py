from pydantic import Field, BaseModel

from .mf_model import MembershipFunctionModel


class TermModel(BaseModel):
    second_name: str = Field(..., min_length=1, max_length=32)
    membership_function: MembershipFunctionModel = Field(default_factory=MembershipFunctionModel, description="Membership function configuration")
    