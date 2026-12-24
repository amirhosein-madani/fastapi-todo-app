from fastapi import APIRouter
from api.v1.accounts import router as accounts_router

router = APIRouter(prefix="/api/v1")

router.include_router(accounts_router)
