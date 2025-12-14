from typing import Dict, Optional, List
from models import UserModel
from bson import ObjectId


class UserRepository:
    """Repository for managing User entities in the database.

    Provides asynchronous methods for CRUD operations on user data
    """
    async def create(self, user_data: Dict[str, str]) -> Optional[Dict[str, str]]:
        """Create a new user in the database.

        Args:
            user_data (Dict[str, str]): Dictionary containing user data such as 
                username, email, password.

        Returns:
            Optional[Dict[str, str]]: Dictionary representation of the created user 
                if successful, None otherwise.
        """
        user = UserModel(**user_data)
        await user.insert()
        return self._to_dict(user)
    
    async def get_by_id(self, id: str) -> Optional[Dict[str, str]]:
        """Get a user from database by their ID.

        Args:
            id (str): The unique identifier of the user to retrieve.

        Returns:
            Optional[Dict[str, str]]: Dictionary representation of the user
                if successful, None if user doesn`t exist. 
        """
        user = await UserModel.get(id)
        result = self._to_dict(user) if user else None
        return result
    
    async def get_by_email(self, email: str) -> Optional[Dict[str, str]]:
        """Get a user from database by their email address.

        Args:
            email (str): The email address of the user to retrieve.

        Returns:
            Optional[Dict[str, str]]: Dictionary representation of the user
                if successful, None if user doesn`t exist.
        """
        user = await UserModel.find_one({"email": email})
        result = self._to_dict(user) if user else None
        return result
    
    async def update(self, id: str, new_email: Optional[str] = None, new_username: Optional[str] = None, new_password: Optional[str] = None) -> Optional[Dict[str, str]]:
        """Update user data with partial updates.

        Args:
            id (str): The unique identifier of the user.
            new_email (Optional[str], optional): New email address. Defaults to None.
            new_username (Optional[str], optional): New username. Defaults to None.
            new_password (Optional[str], optional): New password. Defaults to None.

        Returns:
            Optional[Dict[str, str]]: Dictionary representation of the user
                if successful, None if user not found.
        """
        user = await UserModel.get(id)
        if new_email is not None:
            user.email = new_email
        if new_username is not None:
            user.username = new_username
        if new_password is not None:
            user.password = new_password
        await user.save()
        return self._to_dict(user)
    
    async def delete(self, id: str):
        """Delete a user from the database by their ID.

        Args:
            id (str): The unique identifier of the user to delete.

        Returns:
            bool: True if user was deleted successfully, False if user not found.
        """
        user = await UserModel.get(id)
        await user.delete()
    
    async def change_password(self, id: str, new_password: str) -> Optional[Dict[str, str]]:
        """Change password of user by their ID.

        Args:
            id (str): The unique identifier of the user.
            new_password (str): New password.

        Returns:
            Optional[Dict[str, str]]: Dictionaty representation of the user
                if successful, None if user not found.
        """
        user = await UserModel.get(id)
        user.password = new_password
        await user.save()
        return self._to_dict(user)

    async def change_email(self, id: str, new_email: str) -> Optional[Dict[str, str]]:
        """Change email address of user by their ID.

        Args:
            id (str): The unique identifier of the user.
            new_email (str): New email address.

        Returns:
            Optional[Dict[str, str]]: Dictionary representation of the user
                if successful, None if user not found.
        """
        user = await UserModel.get(id)
        user.email = new_email
        await user.save()
        return self._to_dict(user)
    
    async def change_username(self, id: str, new_username: str) -> Optional[Dict[str, str]]:
        """Change username of user by their ID.

        Args:
            id (str): The unique identifier of the user.
            new_username (str): New username.

        Returns:
            Optional[Dict[str, str]]: Dictionary representation of the user
                if succesful, None if user not found.
        """
        user = await UserModel.get(id)
        user.username = new_username
        await user.save()
        return self._to_dict(user)
    
    async def add_fis_id(self, user_id: str, fis_id: str) -> Optional[List[str]]:
        user = await UserModel.get(user_id)
        user.fis_ids.append(ObjectId(fis_id))
        await user.save()
        return self._to_list_str(user.fis_ids)
    
    async def get_fis_ids_list(self, user_id: str) -> Optional[List]:
        user = await UserModel.get(user_id)
        return self._to_list_str(user.fis_ids)
    
    async def remove_fis_id(self, user_id: str, fis_id: str):
        user = await UserModel.get(user_id)
        user.fis_ids.remove(ObjectId(fis_id))
        await user.save()
        return self._to_list_str(user.fis_ids)
    
    def _to_dict(self, user: UserModel) -> Dict[str, str]:
        user_dict = user.model_dump()
        user_dict["id"] = str(user.id)
        for i, fis_id in enumerate(user_dict["fis_ids"]):
            user_dict["fis_ids"][i] = str(fis_id)
        return user_dict
    
    def _to_list_str(self, fis_ids: List[ObjectId]) -> List[str]:
        for i, fis_id in enumerate(fis_ids):
            fis_ids[i] = str(fis_id)
        return fis_ids
    
    
