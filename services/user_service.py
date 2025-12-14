from email_validator import validate_email, EmailNotValidError, EmailSyntaxError, EmailUndeliverableError
from typing import Dict, Union, List

from exceptions.users_exceptions import EmailIsInvalidException, UserAlreadyExistsException, InvalidAuthorizationException
from repositories import UserRepository
from utils.hash import hash_password, verify_password
from utils.jwt import create_access_token
from utils.validation import is_key_in_dict, is_object_type, has_string_correct_length


class UserService:
    def __init__(self):
        self.user_repository = UserRepository()

    async def create(self, body: Dict[str, str]) -> Dict[str, Union[str, Dict[str, str]]]:
        email = is_key_in_dict("email", body)
        is_object_type(email, "email", str, "string")
        try: validate_email(email)
        except (EmailNotValidError, EmailSyntaxError, EmailUndeliverableError): raise EmailIsInvalidException(email)

        password = is_key_in_dict("password", body)
        is_object_type(password, "password", str, "string")
        has_string_correct_length("password", len(password), 8, 64)

        username = is_key_in_dict("username", body)
        is_object_type(username, "username", str, "string")
        has_string_correct_length("username", len(username), 1, 32)

        user = await self.user_repository.get_by_email(email)
        if user:
            raise UserAlreadyExistsException("email", email)
        user_data = {
            "email": email,
            "password": hash_password(password),
            "username": username
        }
        user = await self.user_repository.create(user_data)
        token = create_access_token({"user_id": user["id"]})
        result = {
            "message": "User is registered successfully",
            "data": {
                "token": token,
                "user_id": user["id"]
            }
        }
        return result
    
    async def get(self, user_data: Dict[str, str]) -> Dict[str, Union[str, Dict[str, Union[str, List[str]]]]]:
        email = is_key_in_dict("email", user_data)
        password = is_key_in_dict("password", user_data)

        user = await self.user_repository.get_by_email(email)
        if not user or not verify_password(password, user["password"]):
            raise InvalidAuthorizationException()
        token = create_access_token({"user_id": user["id"]})
        result = {
            "message": "User is authorized successfully",
            "data": {
                "token": token,
                "user_id": user["id"],
                "email": user["email"],
                "username": user["username"],
                "fis_ids": user["fis_ids"]
            }
        }
        return result
    
    async def change_password(self, user: Dict[str, str], user_data: Dict[str, str]) -> bool:
        current_password = is_key_in_dict("current_password", user_data)

        new_password = is_key_in_dict("new_password", user_data)
        is_object_type(new_password, "new_password", str, "string")
        has_string_correct_length("new_password", len(new_password), 8, 64)

        if not verify_password(current_password, user["password"]):
            raise InvalidAuthorizationException()
        await self.user_repository.change_password(user["id"], hash_password(new_password))
        return True

    async def delete(self, user_id: str):
        user = await self.user_repository.get_by_id(user_id)
        await self.user_repository.delete(user_id)
        return True
