import logging
from http import HTTPStatus

from fastapi import HTTPException, Request, status
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from starlette.exceptions import HTTPException as StarletteHTTPException

logger = logging.getLogger(__name__)


# ==================== Custom Exceptions ====================


class PermissionDenied(HTTPException):
    def __init__(self, detail: str = "Permission Denied") -> None:
        super().__init__(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=detail,
        )


class AuthenticationFailed(HTTPException):
    def __init__(self, detail: str = "Authentication Failed") -> None:
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=detail,
        )


class NotAuthenticated(HTTPException):
    def __init__(self, detail: str = "Not Authenticated") -> None:
        super().__init__(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=detail,
        )


class CustomValidationException(HTTPException):
    def __init__(
        self,
        detail: str = "Error in validating data",
        status_code: int = status.HTTP_422_UNPROCESSABLE_ENTITY,
    ) -> None:
        super().__init__(
            status_code=status_code,
            detail=detail,
        )


class BadRequest(HTTPException):
    def __init__(self, detail: str = "Bad Request") -> None:
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=detail,
        )


class NotFound(HTTPException):
    def __init__(self, detail: str = "Not Found") -> None:
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=detail,
        )


# ==================== Exception Handlers ====================


def custom_validation_exception_handler(
    request: Request,
    exc: CustomValidationException,
) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": {
                "status_code": exc.status_code,
                "message": HTTPStatus(exc.status_code).description,
                "detail": exc.detail,
            }
        },
        headers=exc.headers,
    )


def validation_exception_handler(
    request: Request,
    exc: RequestValidationError,
) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "error": {
                "status_code": status.HTTP_422_UNPROCESSABLE_ENTITY,
                "message": HTTPStatus(status.HTTP_422_UNPROCESSABLE_ENTITY).description,
                "detail": jsonable_encoder(exc.errors()),
            }
        },
    )


def http_exception_handler(
    request: Request,
    exc: StarletteHTTPException,
) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": {
                "status_code": exc.status_code,
                "message": HTTPStatus(exc.status_code).description,
                "detail": exc.detail,
            }
        },
        headers=exc.headers,
    )


def internal_server_error_handler(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    logger.error(
        "Unhandled exception occurred",
        exc_info=(type(exc), exc, exc.__traceback__),
    )

    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "error": {
                "status_code": status.HTTP_500_INTERNAL_SERVER_ERROR,
                "message": "Internal Server Error",
                "detail": "An unexpected error occurred.",
            }
        },
    )
