from pydantic import Field, BaseModel, ConfigDict
from typing import List, Optional, Dict, Any


class RuleConsequenceModel(BaseModel):
    variable: str = Field(..., description="Output variable name")
    term: str = Field(..., description="Fuzzy term")


class RuleModel(BaseModel):
    antecedent: List[RuleConsequenceModel] = Field(..., description="Antecedent")
    consequent: List[RuleConsequenceModel] = Field(..., description="Consequent")
