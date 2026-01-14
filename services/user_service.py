from repositories.user_repository import UserRepository
from passlib.hash import bcrypt
from fastapi import HTTPException
from core.jwt_handler import create_token

class UserService:
    def __init__(self):
        self.repo = UserRepository()

    async def signup(self, user_data: dict):  # Accept full dict
        email = user_data.get("email")
        existing = await self.repo.get_user_by_email(email)
        if existing:
            raise HTTPException(status_code=400, detail="User already exists")
        return await self.repo.create_user(user_data)

    async def login(self, email: str, password: str):
        user = await self.repo.get_user_by_email(email)
        if not user or not bcrypt.verify(password, user["password"]):
            raise HTTPException(status_code=401, detail="Invalid credentials")
        token = create_token({"user_id": str(user["_id"]), "email": user["email"]})
        return token
