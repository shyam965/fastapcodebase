from fastapi import FastAPI
from api.user_routes import router
from core.middleware import JWTMiddleware

app = FastAPI()
app.include_router(router)
app.add_middleware(JWTMiddleware)
