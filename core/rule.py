from typing import Any, List, Dict


class Rule:
    def __init__(self, antecedent: List[Dict], consequent: List[Dict]):
        self.antecedent = antecedent
        self.consequent = consequent

    def export_rule(self):
        return {
            "antecedent": self.antecedent,
            "consequent": self.consequent
        }