import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from routes import user_router, fuzzy_router, api_router
from utils.database import init_database
from utils.auth_middleware import auth_middleware

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_database()
    print("Application started")
    yield
    print("Application shutdown")

app = FastAPI(
    title="User API",
    description="API for user management",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.middleware("http")(auth_middleware)

app.include_router(user_router)
app.include_router(fuzzy_router)
app.include_router(api_router)

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        workers=1
    )