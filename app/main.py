from fastapi import FastAPI, APIRouter
from app.core.config import settings
from app.api.routes import auth, users, health

app = FastAPI(title=settings.PROJECT_NAME)


api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["Auth"])
api_router.include_router(users.router, prefix="/users", tags=["Users"])
api_router.include_router(health.router, prefix="/health", tags=["Health"])

app.include_router(api_router, prefix=settings.API_V1_STR)