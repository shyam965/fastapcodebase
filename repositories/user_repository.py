from db.mongo import db
from core.enums import Collections
from passlib.hash import bcrypt
from bson import ObjectId


class UserRepository:
    def __init__(self):
        self.collection = db[Collections.USERS.value]

    async def create_user(self, user_data: dict):
        user_data["password"] = bcrypt.hash(user_data["password"])  # hash the password
        user_data["role"] = "user"  # default role
        result = await self.collection.insert_one(user_data)
        return str(result.inserted_id)

    async def get_user_by_email(self, email: str):
        return await self.collection.find_one({"email": email})
