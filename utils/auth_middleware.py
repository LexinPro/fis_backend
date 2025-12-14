from fastapi import Request
from fastapi.responses import JSONResponse
from .jwt import verify_token
from repositories.user_repository import UserRepository
import re

user_repository = UserRepository()

PUBLIC_ROUTES = [ 
    "/docs",
    "/openapi.json",
    "/evaluate"
]

PUBLIC_PREFIXES = [
    "/delete",
    "/auth/",
    "/api"
]

async def auth_middleware(request: Request, call_next):
    if request.method == "OPTIONS":
        return await call_next(request)
    if request.url.path in PUBLIC_ROUTES:
        return await call_next(request)
    if any(request.url.path.startswith(prefix) for prefix in PUBLIC_PREFIXES):
        return await call_next(request)
    auth_header = request.headers.get("Authorization")
    if not auth_header:
        return JSONResponse(
            status_code=401,
            content={
                "status": 401,
                "message": "Требуется авторизация. Отсутствует токен."
            }
        )
    if not auth_header.startswith("Bearer "):
        return JSONResponse(
            status_code=401,
            content={
                "status": 401,
                "message": "Неверный формат токена. Используйте: Bearer <token>"
            }
        )
    token = auth_header.replace("Bearer ", "").strip()
    if not token:
        return JSONResponse(
            status_code=401,
            content={
                "status": 401,
                "message": "Токен не может быть пустым"
            }
        )
    payload = verify_token(token)
    if payload is None:
        return JSONResponse(
            status_code=401,
            content={
                "status": 401,
                "message": "Невалидный или просроченный токен"
            }
        )
    user_id = payload.get("user_id")
    if user_id is None:
        return JSONResponse(
            status_code=401,
            content={
                "status": 401,
                "message": "Токен не содержит идентификатор пользователя"
            }
        )
    try:
        user = await user_repository.get_by_id(user_id)
        if user is None:
            return JSONResponse(
                status_code=401,
                content={
                    "status": 401,
                    "message": "Пользователь не найден"
                }
            )
        request.state.user = user
        response = await call_next(request)
        return response
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={
                "status": 500,
                "message": f"Ошибка сервера: {str(e)}"
            }
        )
