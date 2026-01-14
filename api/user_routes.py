from fastapi import APIRouter, Request
from models.user_model import UserIn
from services.user_service import UserService
from core.response_handler import success_response, error_response

router = APIRouter()
service = UserService()

@router.post("/signup")
async def signup(request: Request):
    try:
        data: dict = await request.json()  # data as dict
        email = data.get("email")
        password = data.get("password")

        if not email or not password:
            return error_response(message="Email and password are required", status_code=422)

        user_id = await service.signup(data)  # send full dict
        return success_response(data={"user_id": user_id}, message="User registered successfully")

    except Exception as e:
        return error_response(message=str(e))

@router.post("/login")
async def login(user: UserIn):
    try:
        token = await service.login(user.email, user.password)
        return success_response(data={"access_token": token}, message="Login successful")
    except Exception as e:
        return error_response(message=str(e), status_code=401)
