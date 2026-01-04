from datetime import datetime, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException, status

from app.core import security, jwt
from app.core.config import settings
from app.core.exceptions import RefreshTokenExpired
from app.models.user import User
from app.models.token import RefreshToken
from app.schemas.user import UserCreate
from app.schemas.token import Token

async def authenticate_user(session: AsyncSession, email: str, password: str) -> User | None:
    result = await session.execute(select(User).where(User.email == email))
    user = result.scalars().first()
    if not user:
        return None
    if not security.verify_password(password, user.password_hash):
        return None
    return user

async def create_user(session: AsyncSession, user_in: UserCreate) -> User:
    result = await session.execute(select(User).where(User.email == user_in.email))
    if result.scalars().first():
        raise HTTPException(status_code=400, detail="Email already registered")
    
    db_user = User(
        email=user_in.email,
        password_hash=security.get_password_hash(user_in.password),
        role="user"
    )
    session.add(db_user)
    await session.commit()
    await session.refresh(db_user)
    return db_user

async def create_tokens(session: AsyncSession, user_id: str) -> Token:
    
    access_token = jwt.create_access_token(subject=user_id)
    
    
    raw_refresh_token = security.generate_random_token()
    token_hash = security.get_token_hash(raw_refresh_token)
    
    expires_at = datetime.utcnow() + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
    
    db_refresh = RefreshToken(
        user_id=user_id,
        token_hash=token_hash,
        expires_at=expires_at
    )
    session.add(db_refresh)
    await session.commit()
    
    return Token(
        access_token=access_token,
        refresh_token=raw_refresh_token,
        expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60
    )

async def refresh_access_token(session: AsyncSession, raw_refresh_token: str) -> Token:
    token_hash = security.get_token_hash(raw_refresh_token)
    
    result = await session.execute(select(RefreshToken).where(RefreshToken.token_hash == token_hash))
    db_token = result.scalars().first()
    
    if not db_token:
        raise RefreshTokenExpired
    
    if db_token.revoked_at or db_token.expires_at < datetime.utcnow():
        raise RefreshTokenExpired

    
    db_token.revoked_at = datetime.utcnow() 
    session.add(db_token)
    
    
    return await create_tokens(session, db_token.user_id)

async def revoke_refresh_token(session: AsyncSession, raw_refresh_token: str) -> None:
    token_hash = security.get_token_hash(raw_refresh_token)
    result = await session.execute(select(RefreshToken).where(RefreshToken.token_hash == token_hash))
    db_token = result.scalars().first()
    
    if db_token:
        db_token.revoked_at = datetime.utcnow()
        session.add(db_token)
        await session.commit()