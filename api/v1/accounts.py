from fastapi import APIRouter, Depends
from libs.auth.jwt_cookie_authentication import get_authenticated_user
from schemas.accounts import MeResponseSchema
from models.accounts import UserModel

router = APIRouter(
    prefix="/accounts",
    tags=["accounts"],
)


@router.post("/login")
def login():
    pass


@router.post("/logout")
def logout():
    pass


@router.post("/register")
def register():
    pass


@router.get("/me")
def get_current_user():
    pass


@router.post("/refresh-token", response_model=MeResponseSchema)
def refresh_token(current_user: UserModel = Depends(get_authenticated_user)):
    return {
        "user_id": current_user.id,
        "first_name": current_user.first_name,
        "phone_number": current_user.phone_number,
        "status": current_user.status,
    }
