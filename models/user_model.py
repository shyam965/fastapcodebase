from pydantic import BaseModel, EmailStr
from core.enums import UserRole

class UserIn(BaseModel):
    email: EmailStr
    password: str

    class Config:
        extra = "forbid"  # Disallow extra fields

class UserOut(BaseModel):
    id: str
    email: EmailStr
    role: UserRole = UserRole.USER
