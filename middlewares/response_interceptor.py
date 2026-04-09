import json
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response
from typing import Callable
from fastapi import Request


class ResponseInterceptor(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        response = await call_next(request)

        # Skip documentation and non-JSON responses
        path = request.url.path
        if (
            path.startswith("/docs")
            or path.startswith("/openapi.json")
            or path.startswith("/redoc")
        ):
            return response

        content_type = response.headers.get("Content-Type", "")
        if "application/json" not in content_type:
            return response

        # Consume the response body
        body = b""
        async for chunk in response.body_iterator:
            body += chunk

        try:
            # Attempt to decode JSON
            content = json.loads(body)

            # Check if it's already an error response or already wrapped
            if isinstance(content, dict) and (
                content.get("success") is not None or "data" in content
            ):
                modified_body = body
            else:
                # Wrap the data
                wrapped_content = {"success": True, "data": content}
                modified_body = json.dumps(wrapped_content).encode("utf-8")

            # Reconstruct the response with modified body
            # We filter out Content-Length from original headers as Response will re-set it
            original_headers = {
                k: v
                for k, v in response.headers.items()
                if k.lower() != "content-length"
            }

            return Response(
                content=modified_body,
                status_code=response.status_code,
                headers=original_headers,
                media_type="application/json",
            )

        except Exception:
            # If not valid JSON or any error, return original body
            original_headers = {
                k: v
                for k, v in response.headers.items()
                if k.lower() != "content-length"
            }
            return Response(
                content=body,
                status_code=response.status_code,
                headers=original_headers,
                media_type=content_type,
            )
