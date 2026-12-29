from repositories.user_repository import UserRepository
from schemas.accounts import LoginRequestSchema


class UserService:

    def __init__(user_repository: UserRepository):
        self.user_repository = user_repository

    def login(self, data: LoginRequestSchema):

        user = self.user_repository.get_by_username(username=data.username)

        if user is None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=Messages.INVALID_CREDENTIALS,
            )

        # 3. Verify password
        if not user.verify_password(data.password, user.password):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=Messages.INVALID_CREDENTIALS,
            )

        user_id = user.uuid

        access_token = generate_access_token(user_id=user_id)
        refresh_token = generate_refresh_token(user_id=user_id)

        return access_token, refresh_token
