import uuid
from datetime import datetime
from pydantic import BaseModel, EmailStr, Field

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str = Field(min_length=8, description="Minimum 8 characters")

class UserOut(UserBase):
    id: uuid.UUID
    role: str
    created_at: datetime
    is_active: bool

    class Config:
        from_attributes = True