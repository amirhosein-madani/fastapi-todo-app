from fastapi import APIRouter, Depends
from libs.auth.jwt_cookie_authentication import get_authenticated_user
from schemas.accounts import MeResponseSchema, LoginRequestSchema
from models.accounts import UserModel

router = APIRouter(
    prefix="/accounts",
    tags=["accounts"],
)


@router.post("/login")
def login(data: LoginRequestSchema):
    pass


@router.post("/logout")
def logout():
    pass


@router.post("/register")
def register():
    pass


@router.get("/refresh-token")
def refresh_token():
    pass


@router.post("/me", response_model=MeResponseSchema)
def get_current_user(current_user: UserModel = Depends(get_authenticated_user)):
    return {
        "user_id": current_user.uuid,
        "first_name": current_user.first_name,
        "phone_number": current_user.phone_number,
        "status": current_user.status,
    }
