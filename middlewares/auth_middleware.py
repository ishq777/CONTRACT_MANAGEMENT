from typing import Callable
from services.utility.token import TokenService
from fastapi import Request
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response
from datetime import datetime

by_pass_auth_paths = [
    "/api/v1/auth/login",
    "/api/v1/auth/register",
    "/docs",
    "/openapi.json",    
    "/redoc",
    "/redoc-openapi.json",
    "/public/*",
]  


class AuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        path = request.url.path.rstrip("/")
        if path == "":
            path = "/"

        if (
            path in [p.rstrip("/") for p in by_pass_auth_paths]
            or path in by_pass_auth_paths
            or request.method == "OPTIONS"
        ):
            return await call_next(request)
        
        if path.startswith("/public"):
            return await call_next(request)

        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            return JSONResponse(
                status_code=401,
                headers={
                    "Access-Control-Allow-Origin": "*",
                    "Access-Control-Allow-Methods": "GET, POST, PUT, DELETE, OPTIONS",
                    "Access-Control-Allow-Headers": "Content-Type, Authorization",
                },
                content={
                    "success": False,
                    "status_code": 401,
                    "message": "Invalid or missing token",
                    "error_type": "AuthError",
                    "path": request.url.path,
                    "timestamp": datetime.utcnow().isoformat(),
                },
            )

        payload = None
        try:
            token = auth_header.split(" ")[1]
            payload = TokenService.decode_access_token(token)
        except Exception as e:
            return JSONResponse(
                status_code=401,
                headers={
                    "Access-Control-Allow-Origin": "*",
                    "Access-Control-Allow-Methods": "GET, POST, PUT, DELETE, OPTIONS",
                    "Access-Control-Allow-Headers": "Content-Type, Authorization",
                },
                content={
                    "success": False,
                    "status_code": 401,
                    "message": f"Token validation failed: {str(e)}",
                    "error_type": "AuthError",
                    "path": request.url.path,
                    "timestamp": datetime.utcnow().isoformat(),
                },
            )

        if not payload:
            return JSONResponse(
                status_code=401,
                headers={
                    "Access-Control-Allow-Origin": "*",
                    "Access-Control-Allow-Methods": "GET, POST, PUT, DELETE, OPTIONS",
                    "Access-Control-Allow-Headers": "Content-Type, Authorization",
                },
                content={
                    "success": False,
                    "status_code": 401,
                    "message": "Invalid token",
                    "error_type": "AuthError",
                    "path": request.url.path,
                    "timestamp": datetime.utcnow().isoformat(),
                },
            )

        request.state.user = payload
        return await call_next(request)
