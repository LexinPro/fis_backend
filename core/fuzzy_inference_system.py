from core.linguistic_variable import LinguisticVariable, Term
from core.rule import Rule
from core.types import MembershipFunctionType, VariableType
from typing import Dict, List, Any
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import re


class FuzzyInferenceSystem:
    """_summary_

    Attributes:
        name (str): Name FIS
        rules (List[Rule]): Rule base
        variables (Dict[str, Dict[str, LinguisticVariable]]): Linguistic variables of the FIS (input/output)
    """

    def __init__(self):
        self.name = None
        self.second_name = None
        self.rules: List[Rule] = []
        self.variables: Dict[str, Dict[str, LinguisticVariable]] = {
            VariableType.INPUT.value: dict(),
            VariableType.OUTPUT.value: dict()
        }

    def __str__(self, count_space: int = 3) -> str:
        tab = " " * count_space
        result = []
        result.append(f"System name: {self.name}")

        for variable_type in self.variables.keys():
            result.append(f"{variable_type.capitalize()} variables:")
            for variable in self.variables[variable_type].values():
                result.append(f"{tab}{variable.name}")
                result.append(f"{tab*2}universe: {variable.universe}")
                result.append(f"{tab*2}terms:")
                for term in variable.terms.values():
                    result.append(f"{tab*3}{term.name}")
                    result.append(f"{tab*4}membership_function:")
                    result.append(f"{tab*5}type: {term.membership_function.type}")
                    result.append(f"{tab*5}params: {term.membership_function.params}")
        
        result.append(f"Rules ({len(self.rules)}):")
        for i, rule in enumerate(self.rules):
            row = f"{tab}{i + 1}. IF "
            row += " AND ".join([f"{variable['variable']}({variable['term']})" for variable in rule.antecedent])
            row += " THEN "
            row += ", ".join([f"{variable['variable']}({variable['term']})" for variable in rule.consequent])
            result.append(row)

        return "\n".join(result)

    def import_system(self, system_config: Dict[str, Any]) -> None:
        name = system_config["name"]
        second_name = system_config["second_name"]
        variables_config = system_config["variables"]
        rules_config = system_config["rules"]
        self._set_system_name(name, second_name)
        self._import_variables(variables_config)
        self._import_rules(rules_config)
    
    def export_system(self) -> Dict[str, Any]:
        system_config = dict()
        self._export_system_name(system_config)
        self._export_variables(system_config)
        self._export_rules(system_config)
        return system_config

    def fit(self, data: Dict[str, np.ndarray]) -> None:
        features = self._extract_features(data)
        self._configure_variables(features)
        self._generate_rule_base(features)
    
    def get_result(self, input: Dict[str, float]):
        simulation = self._transform_to_scikit()
        result = self._infer(simulation, input)
        return result
    
    def _set_system_name(self, name: str, second_name) -> None:
        self._validate_name(name)
        self.name = name
        self.second_name = second_name

    def _import_variables(self, variables_config: Dict[str, Any]) -> None:
        for variable_type, variables_config in variables_config.items():
            for variable_name, variable_config in variables_config.items():
                variable = self._add_variable(variable_type, variable_name)
                variable.import_variable(variable_config)
    
    def _import_rules(self, rules_config: List[Dict[str, Dict[str, str]]]) -> None:
        for rule_config in rules_config:
            antecedent = rule_config["antecedent"]
            consequent = rule_config["consequent"]
            self._add_rule(antecedent, consequent)

    def _export_system_name(self, system_config: Dict[str, Any]) -> None:
        system_config["name"] = self.name
        system_config["second_name"] = self.second_name
    
    def _export_variables(self, system_config: Dict[str, Any]) -> None:
        system_config["variables"] = { VariableType.INPUT.value: dict(), VariableType.OUTPUT.value: dict() }
        for variable_type in self.variables:
            for variable_name, variable in self.variables[variable_type].items():
                system_config["variables"][variable_type][variable_name] = variable.export_variable()
    
    def _export_rules(self, system_config: Dict[str, Any]) -> None:
        system_config["rules"] = list()
        for rule in self.rules:
            system_config["rules"].append(rule.export_rule())

    def _add_variable(self, variable_type: str, variable_name: str) -> LinguisticVariable:
        if variable_name in (*self.variables[VariableType.INPUT.value], *self.variables[VariableType.OUTPUT.value]):
            raise ValueError(f"Linguistic variable '{variable_name}' already exists in FIS '{self.name}'")
        variable = LinguisticVariable(variable_name)
        self.variables[variable_type][variable_name] = variable
        return variable

    def _add_rule(self, antecedent: List[Dict[str, str]], consequent: List[Dict[str, str]]) -> None:
        rule = Rule(antecedent, consequent)
        self.rules.append(rule)

    def _extract_features(self, data: Dict[str, np.ndarray]) -> Dict[str, Dict[str, Dict[str, Any]]]:
        variable_names = list([variable for variable in (*list(self.variables["input"].keys()), *list(self.variables["output"].keys()))])
        result = { VariableType.INPUT.value: dict(), VariableType.OUTPUT.value: dict() }
        for variable_name, variable_data in data.items():
            if variable_name in variable_names:
                variable_type = VariableType.INPUT.value if variable_name in self.variables[VariableType.INPUT.value] else VariableType.OUTPUT.value
                variable = self.variables[variable_type][variable_name]
                centers, u = self._clusterization(variable_data.reshape(1, -1), len(variable.terms))
                min_value = float(np.min(variable_data))
                max_value = float(np.max(variable_data))
                result[variable_type][variable_name] = {
                    "min_value": min_value,
                    "max_value": max_value,
                    "centers": centers,
                    "u": u,
                }
        return result

    @staticmethod
    def _clusterization(data: np.ndarray, count_clusters: int):
        cntr, u, _, _, _, _, _ = fuzz.cluster.cmeans(
            data=data,
            c=count_clusters,
            m=2.0,
            error=0.005,
            maxiter=1000
        )
        centers = cntr.flatten()
        centers.sort()
        u = u[np.argsort(cntr[:, 0])]
        return centers, u
    
    def _configure_variables(self, features: Dict[str, Dict[str, Dict[str, Any]]]):
        for variable_type in features.keys():
            for variable_name, variable_config in features[variable_type].items():
                min_value = variable_config["min_value"]
                max_value = variable_config["max_value"]
                centers = variable_config["centers"]
                variable = self.variables[variable_type][variable_name]
                variable.set_universe([min_value, max_value])
                term_names = list(variable.terms.keys())

                for i, term_name in enumerate(term_names):
                    term = variable.terms[term_name]
                    if i == 0:
                        a = float(centers[i])
                        b = float(centers[i+1])
                        type = MembershipFunctionType.Z_SPLINE.value if variable_type == VariableType.INPUT.value else MembershipFunctionType.Z_LINE.value
                        params = [a, b]
                    elif i == len(term_names) - 1:
                        a = float(centers[i-1])
                        b = float(centers[i])
                        type = MembershipFunctionType.S_SPLINE.value if variable_type == VariableType.INPUT.value else MembershipFunctionType.S_LINE.value
                        params = [a, b]
                    else:
                        a = float(centers[i-1])
                        b = float(centers[i])
                        c = float(centers[i+1])
                        type = MembershipFunctionType.BELL.value if variable_type == VariableType.INPUT.value else MembershipFunctionType.TRAPEZOIDAL.value
                        params = [a, b, b, c]
                    term.set_membership_function(type, params)
    
    def _generate_rule_base(self, features):
        rules = self._process_u(features)
        rules = self._process_rules(rules)
        self._build_rules(rules)

    def _process_u(self, features: Dict[str, Dict[str, Dict[str, Any]]]):
        result = dict()
        n_samples = min(
            len(variable_features["u"][0])
            for vars_by_type in features.values()
            for variable_features in vars_by_type.values()
        )

        for i in range(n_samples):
            terms = { VariableType.INPUT.value: list(), VariableType.OUTPUT.value: list(), "force": 1 }
            for variable_type in features.keys():
                for variable_name, variable_features in features[variable_type].items():
                    term_names = list(self.variables[variable_type][variable_name].terms.keys())
                    term_count = len(term_names)
                    membership_values = list()
                    for j in range(term_count):
                        membership_values.append(variable_features["u"][j][i])
                    index_max_value = np.argmax(membership_values)
                    max_value = membership_values[index_max_value]
                    terms["force"] *= max_value
                    term_name = term_names[index_max_value]
                    terms[variable_type].append("||".join((variable_name, term_name)))
            input_key_tuple = tuple(terms["input"])
            output_key_tuple = tuple(terms["output"])
            if input_key_tuple not in result:
                result[input_key_tuple] = dict()
                result[input_key_tuple][output_key_tuple] = { "count": 1, "force": terms["force"] }
            elif output_key_tuple not in result[input_key_tuple]:
                result[input_key_tuple][output_key_tuple] = { "count": 1, "force": terms["force"] }
            else:
                result[input_key_tuple][output_key_tuple]["count"] += 1
                result[input_key_tuple][output_key_tuple]["force"] += terms["force"]
        return result

    def _process_rules(self, rules):
        result = list()
        for input_key_tuple, output_dict in rules.items():
            result.append({
                "antecedent": list(),
                "consequent": list()
            })
            for input_term in input_key_tuple:
                variable, term = input_term.split("||")
                result[-1]["antecedent"].append({
                    "variable": variable,
                    "term": term
                })
            if len(output_dict) > 1:
                candidates = list({ "key": output_key_tuple, "force": output_params["force"], "count": output_params["count"] } for output_key_tuple, output_params in output_dict.items())
                output = sorted(candidates, key=lambda x: (-x['force'], -x['count']))[0]["key"]
            else:
                output = list(output_dict.keys())[0]
            for output_term in output:
                variable, term = output_term.split("||")
                result[-1]["consequent"].append({
                    "variable": variable,
                    "term": term
                })
        return result

    def _build_rules(self, rules):
        for rule in rules:
            self.rules.append(Rule(rule["antecedent"], rule["consequent"]))

    @staticmethod
    def _validate_name(name: str) -> None:
        pattern = r"^[a-zA-Z0-9_]+$"
        return bool(re.match(pattern, name))
    
    def _transform_to_scikit(self):
        input_variables, output_variables = self._transform_variables()
        rules = self._tranform_rules(input_variables, output_variables)
        system = ctrl.ControlSystem(rules)
        simulation = ctrl.ControlSystemSimulation(system)
        return simulation

    def _transform_variables(self):
        input_variables = dict()
        output_variables = dict()
        for variable in self.variables["input"].values():
            universe = np.linspace(*variable.universe, 10000)
            input_variables[variable.name] = ctrl.Antecedent(universe, variable.name)
            for term in variable.terms.values():
                if term.membership_function.type == MembershipFunctionType.Z_SPLINE.value:
                    a, b = term.membership_function.params
                    mf = fuzz.zmf(universe, a, b)
                elif term.membership_function.type == MembershipFunctionType.S_SPLINE.value:
                    a, b = term.membership_function.params
                    mf = fuzz.smf(universe, a, b)
                elif term.membership_function.type == MembershipFunctionType.BELL.value:
                    a, b, c, d = term.membership_function.params
                    mf_left = fuzz.smf(universe, a, b)
                    mf_right = fuzz.zmf(universe, c, d)
                    mf = np.minimum(mf_left, mf_right)
                input_variables[variable.name][term.name] = mf
        for variable in self.variables["output"].values():
            min_value, max_value = variable.universe
            universe = np.linspace(min_value, max_value, 10000)
            output_var = ctrl.Consequent(universe, variable.name)
            output_var.defuzzify_method = 'mom'
            output_variables[variable.name] = output_var
            for term in variable.terms.values():
                if term.membership_function.type == MembershipFunctionType.Z_LINE.value:
                    a, b = term.membership_function.params
                    mf = fuzz.trapmf(universe, [min_value, min_value, a, b])
                elif term.membership_function.type == MembershipFunctionType.S_LINE.value:
                    a, b = term.membership_function.params
                    mf = fuzz.trapmf(universe, [a, b, max_value, max_value])
                elif term.membership_function.type == MembershipFunctionType.TRAPEZOIDAL.value:
                    a, b, c, d = term.membership_function.params
                    mf = fuzz.trapmf(universe, [a, b, c, d])
                output_variables[variable.name][term.name] = mf
        return input_variables, output_variables

    def _tranform_rules(self, input_variables, output_variables):
        rules = list()
        for rule in self.rules:
            for k, variable in enumerate(rule.antecedent):
                if k == 0:
                    antecedent = input_variables[variable["variable"]][variable["term"]]
                else:
                    antecedent = antecedent & input_variables[variable["variable"]][variable["term"]]
            for k, variable in enumerate(rule.consequent):
                if k == 0:
                    consequent = output_variables[variable["variable"]][variable["term"]]
                else:
                    consequent = consequent & output_variables[variable["variable"]][variable["term"]]
            rules.append(ctrl.Rule(antecedent, consequent))
        return rules

    def _infer(self, simulation, input: Dict[str, float]):
        for variable, value in input.items():
            simulation.input[variable] = value
        simulation.compute()
        result = dict()
        for key, value in simulation.output.items():
            result[key] = float(value)
        return result
