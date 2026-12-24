from fastapi import APIRouter

router = APIRouter(
    prefix="/accounts",
    tags=["accounts"],
)


@router.post("/login")
async def login():
    pass


@router.post("/logout")
async def logout():
    pass


@router.post("/register")
async def register():
    pass


@router.get("/me")
async def get_current_user():
    pass


@router.post("/refresh-token")
async def refresh_token():
    pass
