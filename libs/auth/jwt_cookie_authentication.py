import jwt
from fastapi import HTTPException, status, Request, Depends
from datetime import datetime, timedelta, timezone
from sqlalchemy.orm import Session
from models.accounts import UserModel
from core.config import settings
from core.database import get_db
from messages.accounts import Messages

SECRET_KEY = settings.SECRET_KEY
ALGORITHM = settings.ALGORITHM

JWT_ACCESS_TOKEN_EXPIRATION_MINUTES = settings.JWT_ACCESS_TOKEN_EXPIRATION_MINUTES
JWT_REFRESH_TOKEN_EXPIRATION_DAYS = settings.JWT_REFRESH_TOKEN_EXPIRATION_DAYS


def generate_token(user_uuid: int, expires_delta: timedelta, token_type: str):

    now = datetime.now(timezone.utc)

    payload = {
        "type": token_type,
        "sub": str(user_uuid),
        "iat": now,
        "exp": now + expires_delta,
    }

    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def generate_access_token(user_uuid: int):

    return generate_token(
        user_uuid, timedelta(minutes=JWT_ACCESS_TOKEN_EXPIRATION_MINUTES), "access"
    )


def generate_refresh_token(user_uuid: int):

    return generate_token(
        user_uuid, timedelta(days=JWT_REFRESH_TOKEN_EXPIRATION_DAYS), "refresh"
    )


def decode_token(token: str, expected_type: str):
    # is token ok or not
    try:
        decoded = jwt.decode(token, key=SECRET_KEY, algorithms=[ALGORITHM])

        user_uuid = decoded.get("sub")
        token_type = decoded.get("type")

        # is use_id inside or not
        if not user_uuid:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token payload"
            )

        # type of token
        if token_type != expected_type:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token type"
            )

        return user_uuid

    # is expired or not
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Token has expired"
        )

    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token"
        )


def get_authenticated_user(request: Request, db: Session = Depends(get_db)):
    access_token = request.cookies.get("access_token", None)

    try:

        user_uuid = decode_token(access_token, expected_type="access")

        user_uuid = int(user_uuid)

        user = db.query(UserModel).filter_by(uuid=user_uuid).first()

        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=Messages.AUTHENTICATION_FAILED,
            )

        return user
    except HTTPException:
        raise
