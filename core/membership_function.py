from core.types import MembershipFunctionType, MembershipFunctionCountParameters
from typing import List, Dict


class MembershipFunction:
    def __init__(self, type: str, params: List[float]):
        self.type = type
        self.params = sorted(params) if params else None
        self._validate()
    
    def export_membership_function(self) -> Dict[str, str|List]:
        membership_function_config = dict()
        membership_function_config["type"] = self.type
        membership_function_config["params"] = self.params
        return membership_function_config

    def _validate(self):
        if self.type == MembershipFunctionType.Z_SPLINE.value and len(self.params) != MembershipFunctionCountParameters.Z_SPLINE.value:
            raise ValueError(f"{MembershipFunctionType.Z_SPLINE.value} MF requires exactly {MembershipFunctionCountParameters.Z_SPLINE.value} parameters (given {len(self.params)})")
        elif self.type == MembershipFunctionType.S_SPLINE.value and len(self.params) != MembershipFunctionCountParameters.S_SPLINE.value:
            raise ValueError(f"{MembershipFunctionType.S_SPLINE.value} MF requires exactly {MembershipFunctionCountParameters.S_SPLINE.value} parameters (given {len(self.params)})")
        elif self.type == MembershipFunctionType.BELL.value and len(self.params) != MembershipFunctionCountParameters.BELL.value:
            raise ValueError(f"{MembershipFunctionType.BELL.value} MF requires exactly {MembershipFunctionCountParameters.BELL.value} parameters (given {len(self.params)})")
        elif self.type == MembershipFunctionType.S_LINE.value and len(self.params) != MembershipFunctionCountParameters.S_LINE.value:
            raise ValueError(f"{MembershipFunctionType.S_LINE.value} MF requires exactly {MembershipFunctionCountParameters.S_LINE.value} parameters (given {len(self.params)})")
        elif self.type == MembershipFunctionType.Z_LINE.value and len(self.params) != MembershipFunctionCountParameters.Z_LINE.value:
            raise ValueError(f"{MembershipFunctionType.Z_LINE.value} MF requires exactly {MembershipFunctionCountParameters.Z_LINE.value} parameters (given {len(self.params)})")
        elif self.type == MembershipFunctionType.TRAPEZOIDAL.value and len(self.params) != MembershipFunctionCountParameters.TRAPEZOIDAL.value:
            raise ValueError(f"{MembershipFunctionType.TRAPEZOIDAL.value} MF requires exactly {MembershipFunctionCountParameters.TRAPEZOIDAL.value} parameters (given {len(self.params)})")
