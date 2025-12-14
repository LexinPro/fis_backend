from typing import Dict, Any, List
import re
from core.membership_function import MembershipFunction


class Term:
    def __init__(self, name: str):
        self.name: str = name
        self.second_name : str = None
        self.membership_function: MembershipFunction = None
        self._validate_name()
    
    def import_term(self, term_config: Dict[str, Dict[str, str|List]]):
        second_name = term_config["second_name"]
        type = term_config["membership_function"]["type"]
        params = term_config["membership_function"]["params"]
        self.set_second_name(second_name)
        self.set_membership_function(type, params)
    
    def export_term(self) -> Dict[str, Any]:
        term_config = dict()
        term_config["second_name"] = self.second_name
        term_config["membership_function"] = self.membership_function.export_membership_function()
        return term_config
    
    def set_second_name(self, second_name: str) -> None:
        self.second_name = second_name
        
    def set_membership_function(self, type, params) -> None:
        self.membership_function = MembershipFunction(type, params)

    def _validate_name(self) -> None:
        pattern = r"^[a-zA-Z0-9_]+$"
        return bool(re.match(pattern, self.name))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "membership_function": {
                "type": self.membership_function["type"],
                "params": self.membership_function["params"]
            }
        }
