from fastapi import HTTPException, status
from repositories.user_repository import UserRepository
from schemas.accounts import LoginRequestSchema
from messages.accounts import Messages
from models.accounts import UserStatus
from libs.auth.jwt_cookie_authentication import (
    generate_access_token,
    generate_refresh_token,
)

class UserService:

    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def login(self, data: LoginRequestSchema):

        user = self.user_repository.get_by_email(email=data.email)

        if user is None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=Messages.INVALID_CREDENTIALS,
            )

        if not user.verify_password(data.password, user.password):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=Messages.INVALID_CREDENTIALS,
            )

        if user.status != UserStatus.ACTIVE:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="User account is not active.",
            )

        user_id = user.uuid

        access_token = generate_access_token(user_id=user_id)
        refresh_token = generate_refresh_token(user_id=user_id)

        return access_token, refresh_token
