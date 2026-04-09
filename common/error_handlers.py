import logging
import traceback
from fastapi import Request, FastAPI
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from datetime import datetime

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def add_exception_handlers(app: FastAPI):

    @app.exception_handler(StarletteHTTPException)
    async def http_exception_handler(request: Request, exc: StarletteHTTPException):
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "success": False,
                "status_code": exc.status_code,
                "message": exc.detail,
                "error_type": "HTTPException",
                "path": request.url.path,
                "timestamp": datetime.utcnow().isoformat(),
            },
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request, exc: RequestValidationError
    ):
        # Format validation errors more cleanly
        error_details = []
        for error in exc.errors():
            field = " -> ".join([str(loc) for loc in error.get("loc", [])])
            msg = error.get("msg")
            error_details.append({"field": field, "message": msg})

        return JSONResponse(
            status_code=422,
            content={
                "success": False,
                "status_code": 422,
                "message": "Validation Error",
                "details": error_details,
                "error_type": "ValidationError",
                "path": request.url.path,
                "timestamp": datetime.utcnow().isoformat(),
            },
        )

    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception):
        # Log the full error with traceback
        logger.error(f"Unhandled Exception at {request.url.path}: {str(exc)}")
        logger.error(traceback.format_exc())

        return JSONResponse(
            status_code=500,
            content={
                "success": False,
                "status_code": 500,
                "message": f"Server Error: {str(exc)}",
                "error_type": "InternalServerError",
                "path": request.url.path,
                "timestamp": datetime.utcnow().isoformat(),
            },
        )
