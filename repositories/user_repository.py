from uuid import UUID

from sqlalchemy.orm import Session

from models.accounts import UserModel, UserStatus
from schemas.accounts import RegisterRequestSchema


class UserRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_uuid(self, user_uuid: UUID) -> UserModel | None:
        return self.db.query(UserModel).filter_by(uuid=user_uuid).first()

    def get_by_phone_number(
        self,
        phone_number: str,
    ) -> UserModel | None:
        return self.db.query(UserModel).filter_by(phone_number=phone_number).first()

    def get_by_email(self, email: str) -> UserModel | None:
        return self.db.query(UserModel).filter_by(email=email).first()

    def get_by_id(self, user_id: int) -> UserModel | None:
        return self.db.query(UserModel).filter_by(id=user_id).first()

    def create_user(
        self,
        data: RegisterRequestSchema,
    ) -> UserModel:
        user = UserModel(
            first_name=data.first_name,
            last_name=data.last_name,
            email=data.email,
            phone_number=data.phone_number,
            status=UserStatus.ACTIVE,
        )

        user.set_password(data.password)

        self.db.add(user)
        self.db.flush()

        return user
