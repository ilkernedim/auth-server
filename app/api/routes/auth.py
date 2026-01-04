from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm

from app.schemas.user import UserCreate, UserOut
from app.schemas.token import Token, RefreshTokenRequest
from app.services import auth_service
from app.api.deps import SessionDep, CurrentUser

router = APIRouter()

@router.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
async def register(user_in: UserCreate, session: SessionDep):
    return await auth_service.create_user(session, user_in)

@router.post("/login", response_model=Token)
async def login(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()], session: SessionDep
):
    user = await auth_service.authenticate_user(session, form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    
    return await auth_service.create_tokens(session, user.id)

@router.post("/refresh", response_model=Token)
async def refresh_token(request: RefreshTokenRequest, session: SessionDep):
    return await auth_service.refresh_access_token(session, request.refresh_token)

@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout(request: RefreshTokenRequest, session: SessionDep):
    await auth_service.revoke_refresh_token(session, request.refresh_token)

@router.get("/me", response_model=UserOut)
async def read_users_me(current_user: CurrentUser):
    return current_user