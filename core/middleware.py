from fastapi import Request, HTTPException
from starlette.middleware.base import BaseHTTPMiddleware
from core.jwt_handler import verify_token

class JWTMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        if "authorization" in request.headers:
            token = request.headers["authorization"].split(" ")[1]
            try:
                payload = verify_token(token)
                request.state.user = payload
            except Exception:
                raise HTTPException(status_code=401, detail="Invalid or expired token")
        return await call_next(request)
