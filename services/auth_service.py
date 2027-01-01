from repositories.user_repository import UserRepository
from schemas.accounts import LoginRequestSchema
from messages.accounts import Messages
from models.accounts import UserStatus

from utils.custom_exception_handlers import (
    AuthenticationFailed,
    PermissionDenied,
)

from libs.auth.jwt_cookie_authentication import (
    generate_access_token,
    generate_refresh_token,
)


class UserService:

    def __init__(self, user_repository: UserRepository) -> None:
        self.user_repository = user_repository

    def login(self, data: LoginRequestSchema) -> tuple[str, str]:

        user = self.user_repository.get_by_email(email=data.email)

        if user is None:
            raise AuthenticationFailed(
                detail=Messages.INVALID_CREDENTIALS,
            )

        if not user.verify_password(data.password, user.password):
            raise AuthenticationFailed(
                detail=Messages.INVALID_CREDENTIALS,
            )

        if user.status != UserStatus.ACTIVE:
            raise PermissionDenied(
                detail="User account is not active.",
            )

        user_uuid = user.uuid

        access_token = generate_access_token(user_uuid=user_uuid)
        refresh_token = generate_refresh_token(user_uuid=user_uuid)

        return access_token, refresh_token
