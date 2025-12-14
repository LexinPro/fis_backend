from fastapi import APIRouter, Request, status, Body
from controllers.user_controller import UserController

router = APIRouter()

user_controller = UserController()

from fastapi import status

@router.post(
    "/auth/register",
    summary="Register new user",
    description="Create a new user account with username, email and password",
    responses={
        status.HTTP_200_OK: {
            "description": "Registration successfully",
            "content": {
                "application/json": {
                    "example": {
                        "message": "User is registered successfully",
                        "data": {
                            "user_id": "690c6b05f...",
                            "token": "43fowef02c..."
                        }
                    }
                }
            }
        },
        status.HTTP_400_BAD_REQUEST: {
            "description": "Registration errors",
            "content": {
                "application/json": {
                    "examples": {
                        "Email already exists": {
                            "value": {
                                "message": "User with email 'test@test.com' already exists"
                            }
                        },
                        "Invalid email format": {
                            "value": {
                                "message": "Email 'test@test.com' has invalid format"
                            }
                        },
                        "Invalid field type": {
                            "value": {
                                "message": "Field 'password' must be a string"
                            }
                        },
                        "Field is incorrect length": {
                            "value": {
                                "message": "Field 'password' must be at least 8 characters"
                            }
                        },
                        "Field is required": {
                            "value": {
                                "message": "Field 'email' is required"
                            }
                        }
                    }
                }
            }
        }
    }
)
async def register_user(body: dict = Body(..., example={
    "username": "john_doe",
    "email": "user@example.com", 
    "password": "secure_password123"
})):
    return await user_controller.register_user(body)
    

@router.post(
    "/auth/login",
    summary="Login user",
    description="Authenticate user with email and password",
    responses={
        status.HTTP_200_OK: {
            "description": "Authorization successfully",
            "content": {
                "application/json": {
                    "example": {
                        "message": "User is authorized successfully",
                        "data": {
                            "user_id": "690c6b05f...",
                            "email": "test@test.com",
                            "username": "test",
                            "token": "43fowef02c..."
                        }
                    }
                }
            }
        },
        status.HTTP_400_BAD_REQUEST: {
            "description": "Authorization errors",
            "content": {
                "application/json": {
                    "examples": {
                        "Field is required": {
                            "value": {
                                "message": "Field 'email' is required"
                            }
                        }
                    }
                }
            }
        },
        status.HTTP_401_UNAUTHORIZED: {
            "description": "Authorization errors",
            "content": {
                "application/json": {
                    "examples": {
                        "Invalid credentials": {
                            "value": {
                                "message": "Invalid email or password"
                            }
                        }
                    }
                }
            }
        }
    }
)
async def login_user(body: dict = Body(..., example={
    "email": "user@example.com", 
    "password": "secure_password123"
})):
    return await user_controller.login_user(body)


@router.patch(
    "/profile/change_password"
)
async def change_password(request: Request):
    return await user_controller.change_password(request)


@router.delete(
    "/delete/{user_id}",
    summary="Register new user",
    description="Create a new user account with username, email and password"
)
async def delete_user(request: Request, user_id: str):
    return await user_controller.delete_user(user_id)