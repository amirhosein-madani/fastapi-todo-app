from fastapi import FastAPI, status
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from api.v1.router import router
from utils.custom_exception_handlers import (
    CustomValidationException,
    custom_validation_exception_handler,
    validation_exception_handler,
    http_exception_handler,
    internal_server_error_handler,
)

app = FastAPI(
    title="User Management API",
    description="Enterprise User Management Platform",
    version="1.1.0",
)


# ==================== Exception Handlers ====================

app.add_exception_handler(
    CustomValidationException,
    custom_validation_exception_handler,
)

app.add_exception_handler(
    RequestValidationError,
    validation_exception_handler,
)

app.add_exception_handler(
    StarletteHTTPException,
    http_exception_handler,
)

app.add_exception_handler(
    Exception,
    internal_server_error_handler,
)


# ==================== Health Check ====================


@app.get(
    "/health",
    status_code=status.HTTP_200_OK,
    tags=["Health"],
)
def health_check() -> dict[str, str]:
    return {
        "status": "healthy",
        "message": "API is running",
    }


# ==================== API Router ====================

app.include_router(router)
