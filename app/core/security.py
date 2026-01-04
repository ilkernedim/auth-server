import secrets
import hashlib
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def generate_random_token() -> str:
    """Generates a secure random string for refresh tokens."""
    return secrets.token_urlsafe(32)

def get_token_hash(token: str) -> str:
    """Hashes the refresh token before storing in DB."""
    return hashlib.sha256(token.encode()).hexdigest()