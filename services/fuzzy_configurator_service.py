from typing import Dict, List, Union
import numpy as np
import re

from repositories import FuzzyConfiguratorRepository, UserRepository
from core.fuzzy_inference_system import FuzzyInferenceSystem
from exceptions.general_exceptions import FieldHasInvalidFormatException
from exceptions.fuzzy_exceptions import FisNotFoundException, UserNotHaveFisException
from utils.validation import is_key_in_dict, is_object_type, has_string_correct_length


class FuzzyConfiguratorService:
    def __init__(self):
        self.fuzzy_repository = FuzzyConfiguratorRepository()
        self.user_repository = UserRepository()

    async def create(self, user: Dict[str, str], body: Dict[str, str]) -> Dict[str, Union[str, Dict[str, str]]]:
        name = is_key_in_dict("name", body)
        is_object_type(name, "name", str, "string")
        has_string_correct_length("name", len(name), 1, 32)
        if not re.match(r"^[A-Za-z0-9_]+$", name):
            raise FieldHasInvalidFormatException('name', "english letters, numbers and underscopes")
        
        second_name = body["second_name"] if "second_name" in body else name
        is_object_type(second_name, "second_name", str, "string")
        has_string_correct_length("second_name", len(second_name), 1, 32)
        
        fis_data = {
            "name": name,
            "second_name": second_name
        }
        fis = await self.fuzzy_repository.create(fis_data)
        await self.user_repository.add_fis_id(user["id"], fis["id"])
        result = {
            "message": "Configuration FIS is created",
            "data": {
                "fis_id": fis["id"],
                "key": fis["key"],
                "name": fis["name"],
                "second_name": fis["second_name"]
            }
        }
        return result

    async def get_one(self, user: Dict[str, str], fis_id: str):
        is_object_type(fis_id, "fis_id", str, "string")
        fis = await self.fuzzy_repository.get_by_id(fis_id)
        if not fis:
            raise FisNotFoundException()
        if fis_id not in user["fis_ids"]:
            raise UserNotHaveFisException()
        result = {
            "message": "",
            "data": fis
        }
        return result
    
    async def get_all(self, user: Dict[str, str]):
        fis_ids = user["fis_ids"]
        fises = list()
        for fis_id in fis_ids:
            fis = await self.fuzzy_repository.get_by_id(fis_id)
            fises.append({
                "id": fis["id"],
                "key": fis["key"],
                "name": fis["name"],
                "second_name": fis["second_name"]
            })
        result = {
            "message": "",
            "data": fises
        }
        return result
    
    async def update_config(self, fis_id: str, fis_config: Dict[str, str]):
        await self.fuzzy_repository.update_config(fis_id, fis_config)
        result = {
            "message": "Configuration FIS is updated"
        }
        return result
    
    async def delete(self, user: Dict[str, str], fis_id: str):
        is_object_type(fis_id, "fis_id", str, "string")
        fis = await self.fuzzy_repository.get_by_id(fis_id)
        if not fis:
            raise FisNotFoundException()
        if fis_id not in user["fis_ids"]:
            raise UserNotHaveFisException()
        await self.user_repository.remove_fis_id(user["id"], fis_id)
        await self.fuzzy_repository.delete(fis_id)
        result = {
            "message": "Configuration FIS is deleted successfully"
        }
        return result
    
    async def add_variables(self, fis_id: str, variables: Dict[str, List[Dict[str, str]]]):
        for variable_type in list(variables.keys()):
            for variable in variables[variable_type]:
                variable_name = variable["name"]
                second_name = variable["second_name"]
                await self.fuzzy_repository.add_variable(fis_id, variable_type, variable_name, second_name)
        return True

    async def add_variable(self, fis_id: str, variable: Dict[str, str]):
        is_object_type(fis_id, "fis_id", str, "string")
        fis = await self.fuzzy_repository.get_by_id(fis_id)
        variables = list(fis["variables"]["input"].keys())
        variables.extend(list(fis["variables"]["output"].keys()))

        type = is_key_in_dict("type", variable)
        name = is_key_in_dict("name", variable)
        second_name = variable["second_name"] if "second_name" in variable else name

        if name in variables:
            raise Exception("Переменная существует")

        is_object_type(type, "type", str, "string")
        is_object_type(name, "name", str, "string")
        is_object_type(second_name, "second_name", str, "string")
        has_string_correct_length("name", len(name), 1, 32)
        has_string_correct_length("name", len(second_name), 1, 32)
        if not re.match(r"^[A-Za-z0-9_]+$", name):
            raise FieldHasInvalidFormatException('name', "english letters, numbers and underscopes")
        
        if len(fis["rules"]) != 0:
            await self.fuzzy_repository.reset_config(fis_id)
        fis = await self.fuzzy_repository.add_variable(fis_id, type, name, second_name)
        return fis
    
    async def get_variable(self, fis_id: str, variable_name: str):
        fis = await self.fuzzy_repository.get_by_id(fis_id)
        if variable_name in list(fis["variables"]["input"].keys()):
            variable_type = "input"
        else:
            variable_type = "output"
        variable = fis["variables"][variable_type][variable_name]
        return variable
    
    async def update_variable(self, fis_id: str, variable_name: str, variable_data: str):
        fis = await self.fuzzy_repository.get_by_id(fis_id)
        if variable_name in list(fis["variables"]["input"].keys()):
            variable_type = "input"
        else:
            variable_type = "output"
        await self.fuzzy_repository.update_variable(fis_id, variable_type, variable_name, variable_data)
        if variable_name != variable_data["name"]:
            await self.fuzzy_repository.update_rules_by_variable(fis_id, variable_type, variable_name, variable_data["name"])
        return True
    
    async def add_terms(self, fuzzy_id: str, variable_name: str, terms: List[Dict[str, str]]):
        fis = await self.fuzzy_repository.get_by_id(fuzzy_id)
        if variable_name in list(fis["variables"]["input"].keys()):
            variable_type = "input"
        else:
            variable_type = "output"
        for term in terms:
            term_name = term["name"]
            second_name = term["second_name"]
            await self.fuzzy_repository.add_term(fuzzy_id, variable_type, variable_name, term_name, second_name)
        return True
    
    async def add_term(self, fis_id: str, variable_name: str, term: Dict[str, str]):
        fis = await self.fuzzy_repository.get_by_id(fis_id)
        if variable_name in list(fis["variables"]["input"].keys()):
            variable_type = "input"
        else:
            variable_type = "output"
        term_name = term["name"]
        second_name = term["second_name"]
        if len(fis["rules"]) != 0:
            await self.fuzzy_repository.reset_config(fis_id)
        fis = await self.fuzzy_repository.add_term(fis_id, variable_type, variable_name, term_name, second_name)
        return fis
    
    async def update_term(self, fis_id: str, variable_name: str, term_name: str, term_data: Dict[str, str]):
        fis = await self.fuzzy_repository.get_by_id(fis_id)
        if variable_name in list(fis["variables"]["input"].keys()):
            variable_type = "input"
        else:
            variable_type = "output"
        await self.fuzzy_repository.update_term(fis_id, variable_type, variable_name, term_name, term_data)
        if term_name != term_data["name"]:
            await self.fuzzy_repository.update_rules_by_term(fis_id, variable_type, variable_name, term_name, term_data["name"])
        return fis
    
    async def remove_term(self, fis_id: str, variable_name: str, term: str):
        fis = await self.fuzzy_repository.get_by_id(fis_id)
        if variable_name in list(fis["variables"]["input"].keys()):
            variable_type = "input"
        else:
            variable_type = "output"
        if len(fis["rules"]) != 0:
            await self.fuzzy_repository.reset_config(fis_id)
        fis = await self.fuzzy_repository.remove_term(fis_id, variable_type, variable_name, term)
        return fis
    
    async def reorder_terms(self, fis_id: str, variable_name: str, terms: List[str]):
        fis = await self.fuzzy_repository.get_by_id(fis_id)
        if variable_name in list(fis["variables"]["input"].keys()):
            variable_type = "input"
        else:
            variable_type = "output"
        if len(fis["rules"]) != 0:
            await self.fuzzy_repository.reset_config(fis_id)
        fis = await self.fuzzy_repository.reorder_terms(fis_id, variable_type, variable_name, terms)
        return fis
    
    async def remove_variable(self, fis_id: str, variable: str):
        fis = await self.fuzzy_repository.get_by_id(fis_id)
        if variable in list(fis["variables"]["input"].keys()):
            variable_type = "input"
        else:
            variable_type = "output"
        if len(fis["rules"]) != 0:
            await self.fuzzy_repository.reset_config(fis_id)
        await self.fuzzy_repository.remove_variable(fis_id, variable_type, variable)
        return fis    

    async def fit_fis(self, fis_id: str, data: List[List[str|float]]):
        fis_config = await self.fuzzy_repository.get_by_id(fis_id)
        if len(fis_config["rules"]) != 0:
            fis_config["rules"] = []
            await self.fuzzy_repository.reset_config(fis_id)
        fis = FuzzyInferenceSystem()
        fis.import_system(fis_config)
        headers = data[0]
        result: Dict[str, np.ndarray] = {}
        for i, header in enumerate(headers):
            column_data = []
            for row in data[1:]:
                column_data.append(row[i])
            result[str(header)] = np.array(column_data)
        fis.fit(result)
        new_fis_config = fis.export_system()
        new_fis_config["id"] = fis_id
        await self.fuzzy_repository.update_config(fis_id, new_fis_config)
        return new_fis_config
        
    async def get_result(self, key: str, data: Dict[str, float]):
        fis_config = await self.fuzzy_repository.get_by_key(key)
        fis = FuzzyInferenceSystem()
        fis.import_system(fis_config)
        result = fis.get_result(data)
        return result
