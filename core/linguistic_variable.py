from typing import List, Dict, Optional, Any
from core.term import Term
import re

class LinguisticVariable:
    def __init__(self, name: str):
        self.name : str = name
        self.second_name : str = None
        self.universe : List = list()
        self.terms: Dict[str, Term] = dict()
        self._validate_name()

    def import_variable(self, variable_config: Dict[str, Any]) -> None:
        second_name = variable_config["second_name"]
        universe = variable_config["universe"]
        terms_config = variable_config["terms"]
        self.set_second_name(second_name)
        self.set_universe(universe)
        self._import_terms(terms_config)
    
    def export_variable(self) -> Dict[str, Any]:
        variable_config = {
            "second_name": self.second_name,
            "universe": self.universe,
            "terms": dict()
        }
        for term_name, term in self.terms.items():
            variable_config["terms"][term_name] = term.export_term()
        return variable_config
    
    def set_second_name(self, second_name: str) -> None:
        self.second_name = second_name

    def set_universe(self, universe: List[float]) -> None:
        if universe:
            self.universe = sorted(universe)

    def _import_terms(self, terms_config: Dict[str, Any]) -> None:
        for term_name, term_config in terms_config.items():
            term = self._add_term(term_name)
            term.import_term(term_config)
    
    def _add_term(self, term_name: str) -> Term:
        if term_name in self.terms:
            raise ValueError(f"Term '{term_name}' already exists in variable '{self.name}'")
        term = Term(term_name)
        self.terms[term_name] = term
        return term
    
    def _validate_name(self) -> None:
        pattern = r"^[a-zA-Z0-9_]+$"
        return bool(re.match(pattern, self.name))

    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "universe": self.universe,
            "terms": {name: term.to_dict() for name, term in self.terms.items()}
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'LinguisticVariable':
        variable = cls(name=data["name"], universe=data["universe"])
        for term_data in data["terms"].values():
            variable.add_term(Term.from_dict(term_data))
        return variable