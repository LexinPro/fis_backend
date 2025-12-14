from pydantic import Field, BaseModel
from typing import List, Dict

from .term_model import TermModel


class VariableModel(BaseModel):
    second_name: str = Field(..., min_length=1, max_length=32)
    universe: List[float] = Field(default_factory=list, description="Universe of discourse values")
    terms: Dict[str, TermModel] = Field(..., description="Fuzzy terms for the variable")
