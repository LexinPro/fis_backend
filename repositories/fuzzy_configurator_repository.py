from typing import Dict, Optional, List, Union
from models import FuzzyConfigurationModel, TermModel, RuleConsequenceModel
from bson import ObjectId


class FuzzyConfiguratorRepository:
    async def create(self, fis_data: Dict[str, str]) -> Dict:
        fis_config = FuzzyConfigurationModel(**fis_data)
        await fis_config.insert()
        await fis_config.regenerate_key()
        return self._to_dict(fis_config)
    
    async def get_by_id(self, id: str) -> Dict[str, Union[str, Dict, List]]:
        fis_config = await FuzzyConfigurationModel.get(id)
        result = self._to_dict(fis_config) if fis_config else None
        return result
    
    async def get_by_key(self, key: str) -> Dict[str, Union[str, Dict, List]]:
        fis_config = await FuzzyConfigurationModel.find_one({"key": key})
        result = self._to_dict(fis_config) if fis_config else None
        return result
    
    async def update_config(self, id: int, fis_config: Dict):
        fis = await FuzzyConfigurationModel.get(id)
        return await fis.update({"$set": fis_config})
    
    async def reset_config(self, id: int):
        fis = await FuzzyConfigurationModel.get(id)
        fis.rules = []
        for variable_type in list(fis.variables.keys()):
            for variable_name in list(fis.variables[variable_type].keys()):
                fis.variables[variable_type][variable_name].universe = []
                for term_name in list(fis.variables[variable_type][variable_name].terms.keys()):
                    fis.variables[variable_type][variable_name].terms[term_name].membership_function.type = None
                    fis.variables[variable_type][variable_name].terms[term_name].membership_function.params = None
        await fis.save()

    async def delete(self, id: str):
        fis_config = await FuzzyConfigurationModel.get(id)
        return await fis_config.delete()
    
    async def add_variable(self, id: str, type: str, name: str, second_name):
        fis = await FuzzyConfigurationModel.get(id)
        fis.variables[type][name] = {
            "second_name": second_name,
            "universe": [],
            "terms": dict()
        }
        new_fis = await fis.save()
        return self._to_dict(new_fis)

    async def get_variable(self, id: str, type: str, name: str):
        fis = await FuzzyConfigurationModel.get(id)
        variable = fis.variables[type][name]
        return variable
    
    async def update_variable(self, id: str, type: str, name: str, variable_data: Dict[str, str]):
        fis = await FuzzyConfigurationModel.get(id)
        variable = fis.variables[type][name]
        if variable_data.get("second_name") and variable_data["second_name"] != variable.second_name:
            variable.second_name = variable_data["second_name"]
        new_name = variable_data.get("name")
        new_variables_dict = {}
        for key, value in fis.variables[type].items():
            if key == name and new_name and new_name != name:
                new_variables_dict[new_name] = variable
            else:
                new_variables_dict[key] = value
        fis.variables[type] = new_variables_dict
        await fis.save()

    async def add_term(self, id: str, type: str, variable_name: str, term_name: str, second_name: str):
        fis = await FuzzyConfigurationModel.get(id)
        fis.variables[type][variable_name].terms[term_name] = TermModel(second_name=second_name)
        new_fis = await fis.save()
        return self._to_dict(new_fis)

    async def update_term(self, id: str, type: str, variable_name: str, name: str, term_data: Dict[str, str]):
        fis = await FuzzyConfigurationModel.get(id)
        print(fis.variables[type][variable_name].terms)
        term = fis.variables[type][variable_name].terms[name]
        if term_data.get("second_name") and term_data["second_name"] != term.second_name:
            term.second_name = term_data["second_name"]
        new_name = term_data.get("name")
        new_terms_dict = {}
        for key, value in fis.variables[type][variable_name].terms.items():
            if key == name and new_name and new_name != name:
                new_terms_dict[new_name] = term
            else:
                new_terms_dict[key] = value
        fis.variables[type][variable_name].terms = new_terms_dict
        await fis.save()

    async def reorder_terms(self, id: str, type: str, variable_name: str, terms: List[str]):
        fis = await FuzzyConfigurationModel.get(id)
        new_terms_dict = {}
        for term_name in terms:
            new_terms_dict[term_name] = fis.variables[type][variable_name].terms[term_name]
        fis.variables[type][variable_name].terms = new_terms_dict
        new_fis = await fis.save()
        return self._to_dict(new_fis)

    async def remove_term(self, id: str, type: str, variable_name: str, term_name: str):
        fis = await FuzzyConfigurationModel.get(id)
        fis.variables[type][variable_name].terms.pop(term_name)
        new_fis = await fis.save()
        return self._to_dict(new_fis)

    async def remove_variable(self, id: str, type: str, variable_name: str):
        fis = await FuzzyConfigurationModel.get(id)
        fis.variables[type].pop(variable_name)
        await fis.save()

    async def update_rules_by_variable(self, id: str, type: str, old_variable_name: str, new_variable_name: str):
        fis = await FuzzyConfigurationModel.get(id)
        for rule in fis.rules:
            if type == "input":
                rule.antecedent = list([RuleConsequenceModel(variable=new_variable_name, term=x.term) if x.variable == old_variable_name else x for x in rule.antecedent])
            else:
                rule.consequent = list([RuleConsequenceModel(variable=new_variable_name, term=x.term) if x.variable == old_variable_name else x for x in rule.consequent])
        await fis.save()

    async def update_rules_by_term(self, id: str, type: str, variable_name: str, old_term_name: str, new_term_name: str):
        fis = await FuzzyConfigurationModel.get(id)
        for rule in fis.rules:
            if type == "input":
                print(rule.antecedent)
                rule.antecedent = list([RuleConsequenceModel(variable=x.variable, term=new_term_name) if x.variable == variable_name and x.term == old_term_name else x for x in rule.antecedent])
                print(rule.antecedent)
            else:
                rule.consequent = list([RuleConsequenceModel(variable=x.variable, term=new_term_name) if x.variable == variable_name and x.term == old_term_name else x for x in rule.consequent])
        await fis.save()

    def _to_dict(self, fis_config: FuzzyConfigurationModel) -> Dict:
        fis_dict = fis_config.model_dump()
        fis_dict["id"] = str(fis_dict["id"])
        return fis_dict
