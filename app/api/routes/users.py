from fastapi import APIRouter, Depends
from app.api.deps import get_current_active_superuser
from app.models.user import User  
from app.schemas.user import UserOut

router = APIRouter()


@router.get("/admin-only", response_model=UserOut)
async def admin_check(
    current_user: User = Depends(get_current_active_superuser)
):
    return current_user