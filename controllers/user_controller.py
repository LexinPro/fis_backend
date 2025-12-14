from fastapi import Request
from services import UserService
from fastapi.responses import JSONResponse
from exceptions.users_exceptions import EmailIsInvalidException, UserAlreadyExistsException, InvalidAuthorizationException
from exceptions.general_exceptions import FieldIsIncorrectLengthException, FieldIsNotTypeException, FieldIsRequiredException


class UserController:
    def __init__(self):
        self.user_service = UserService()
    
    async def register_user(self, body: dict) -> JSONResponse:
        try:
            result = await self.user_service.create(body)
            return JSONResponse(
                status_code=201,
                content=result
            )
        except (UserAlreadyExistsException, EmailIsInvalidException, FieldIsNotTypeException, FieldIsIncorrectLengthException, FieldIsRequiredException) as e:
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
        

    async def login_user(self, body: dict) -> JSONResponse:
        try:
            result = await self.user_service.get(body)
            return JSONResponse(
                status_code=200,
                content=result
            )
        except (FieldIsRequiredException, InvalidAuthorizationException) as e:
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
        
    async def change_password(self, request: Request) -> JSONResponse:
        try:
            user = request.state.user
            user_data = await request.json()
            await self.user_service.change_password(user, user_data)
            return JSONResponse(
                status_code=200,
                content={
                    "status": 200,
                    "message": "Password is changed successfully",
                }
            )
        except (InvalidAuthorizationException) as e:
            return JSONResponse(
                status_code=e.status,
                content={
                    "status": 400,
                    "message": str(e)
                }
            )
    
    async def delete_user(self, user_id: str):
        try:
            await self.user_service.delete(user_id)
            return JSONResponse(
                status_code=200,
                content={
                    "status": 200,
                    "message": "User is deleted successfully"
                }
            )
        except InvalidAuthorizationException as e:
            return JSONResponse(
                status_code=e.status,
                content={
                    "status": 400,
                    "message": str(e)
                }
            )
