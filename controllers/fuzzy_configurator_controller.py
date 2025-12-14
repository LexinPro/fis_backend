from fastapi import Request
from fastapi.responses import JSONResponse

from services import FuzzyConfiguratorService
from exceptions.general_exceptions import FieldIsIncorrectLengthException, FieldIsRequiredException, FieldIsNotTypeException, FieldHasInvalidFormatException
from exceptions.fuzzy_exceptions import FisNotFoundException, UserNotHaveFisException


class FuzzyConfiguratorController:
    def __init__(self):
        self.fuzzy_service = FuzzyConfiguratorService()
    
    async def create(self, request: Request, body: dict) -> JSONResponse:
        try:
            user = request.state.user
            result = await self.fuzzy_service.create(user, body)
            return JSONResponse(
                status_code=201,
                content=result
            )
        except (FieldIsNotTypeException, FieldIsIncorrectLengthException, FieldIsRequiredException, FieldHasInvalidFormatException) as e:
            return JSONResponse(
                status_code=e.status,
                content={
                    "message": str(e)
                }
            )
        except Exception as e:
            return JSONResponse(
                status_code=500,
                content={
                    "message": str(e)
                }
            )
        
    async def get_one(self, request: Request, fis_id: str):
        try:
            user = request.state.user
            result = await self.fuzzy_service.get_one(user, fis_id)
            return JSONResponse(
                status_code=200,
                content=result
            )
        except Exception as e:
            return JSONResponse(
                status_code=500,
                content={
                    "message": str(e)
                }
            )
        
    async def patch_config(self, request: Request, fis_id: str):
        try:
            body = await request.json()
            result = await self.fuzzy_service.update_config(fis_id, body)
            return JSONResponse(
                status_code=200,
                content=result
            )
        except Exception as e:
            return JSONResponse(
                status_code=500,
                content=str(e)
            )
        
    
    async def delete(self, request: Request, fis_id: str):
        try:
            user = request.state.user
            result = await self.fuzzy_service.delete(user, fis_id)
            return JSONResponse(
                status_code=200,
                content=result
            )
        except (FisNotFoundException, UserNotHaveFisException) as e:
            return JSONResponse(
                status_code=e.status,
                content={
                    "message": str(e)
                }
            )
        except Exception as e:
            return JSONResponse(
                status_code=500,
                content={
                    "message": str(e)
                }
            )
            
    
    async def add_variables(self, request: Request, fis_id: str):
        body = await request.json()
        await self.fuzzy_service.add_variables(fis_id, body)
        return JSONResponse(
            status_code=200,
            content={
                "status": 200,
                "message": "Variables added"
            }
        )
    
    async def add_variable(self, request: Request, fis_id: str):
        body = await request.json()
        fis = await self.fuzzy_service.add_variable(fis_id, body)
        return JSONResponse(
            status_code=200,
            content={
                "message": "Variable added",
                "data": fis
            }
        )
    
    async def get_variable(self, request: Request, fis_id: str, variable_name: str):
        result = await self.fuzzy_service.get_variable(fis_id, variable_name)
        return JSONResponse(
            status_code=200,
            content={
                "message": "Success",
                "data": result
            }
        )
    
    async def patch_variable(self, request: Request, fis_id: str, variable_name: str):
        body = await request.json()
        await self.fuzzy_service.update_variable(fis_id, variable_name, body)
        return JSONResponse(
            status_code=200,
            content={
                "message": "Success"
            }
        )
    
    async def add_terms(self, request: Request, fis_id: str, variable: str):
        body = await request.json()
        await self.fuzzy_service.add_terms(fis_id, variable, body)
        return JSONResponse(
            status_code=200,
            content={
                "status": 200,
                "message": "Terms added"
            }
        )
    
    async def add_term(self, request: Request, fis_id: str, variable: str):
        body = await request.json()
        fis = await self.fuzzy_service.add_term(fis_id, variable, body)
        return JSONResponse(
            status_code=200,
            content={
                "message": "Term added",
                "data": fis
            }
        )
    
    async def patch_term(self, request: Request, fis_id: str, variable_name: str, term_name: str):
        body = await request.json()
        await self.fuzzy_service.update_term(fis_id, variable_name, term_name, body)
        return JSONResponse(
            status_code=200,
            content={
                "message": "Term added"
            }
        )
    
    async def reorder_terms(self, request: Request, fis_id: str, variable_name: str):
        body = await request.json()
        fis = await self.fuzzy_service.reorder_terms(fis_id, variable_name, body)
        return JSONResponse(
            status_code=200,
            content={
                "message": "Term added",
                "data": fis
            }
        )

    async def remove_term(self, request: Request, fis_id: str, variable: str, term: str):
        fis = await self.fuzzy_service.remove_term(fis_id, variable, term)
        return JSONResponse(
            status_code=200,
            content={
                "message": "Term removed",
                "data": fis
            }
        )
    
    async def remove_variable(self, request: Request, fis_id: str, variable: str):
        await self.fuzzy_service.remove_variable(fis_id, variable)
        return JSONResponse(
            status_code=200,
            content={
                "status": 200,
                "message": "Variable removed"
            }
        )
    
    async def fit_fis(self, request: Request, fis_id):
        body = await request.json()
        fis = await self.fuzzy_service.fit_fis(fis_id, body)
        return JSONResponse(
            status_code=200,
            content={
                "message": "Система обучена",
                "data": fis
            }
        )
    
    async def get_result(self, request: Request):
        key = request.headers.get("Key")
        body = await request.json()
        data = await self.fuzzy_service.get_result(key, body)
        return JSONResponse(
            status_code=200,
            content={
                **data
            }
        )
