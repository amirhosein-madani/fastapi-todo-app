from pydantic import BaseModel, Field, field_validator, model_validator, EmailStr
from models.accounts import UserStatus


class LoginRequestSchema(BaseModel):
    username: str
    password: str


class RegisterRequestSchema(BaseModel):
    first_name: str = Field(...)
    last_name: str = Field(...)

    phone_number: str = Field(..., pattern=r"^\d{11}$")

    email: EmailStr | None = None

    password: str = Field(default=None, min_length=8, max_length=30)

    password2: str = Field(default=None, min_length=8, max_length=30)

    @field_validator("password")
    @classmethod
    def validate_password(cls, value):

        if not any(char.isupper() for char in value):
            raise ValueError("Password must contain an uppercase letter")

        if not any(char.isdigit() for char in value):
            raise ValueError("Password must contain a number")

        if not any(not char.isalnum() for char in value):
            raise ValueError("Password must contain at least one special character")

        return value

    @model_validator(mode="after")
    def validate_passwords_match(self):
        if self.password is None and self.password2 is None:
            return self

        if self.password != self.password2:
            raise ValueError("Passwords do not match")

        return self


class ResponseBaseSchema(BaseModel):
    detail: str


class LoginResponseSchema(ResponseBaseSchema):
    pass


class MeResponseSchema(BaseModel):
    user_id: int
    first_name: str
    phone_number: str = Field(..., pattern=r"^\d{11}$")
    status: UserStatus
