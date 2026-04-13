from fastapi import APIRouter, Depends, Security
from app.core.security import get_current_user
from app.models.user import User

router = APIRouter(prefix="/items", tags=["items"])

@router.get(
    "/",
    dependencies=[Security(get_current_user, scopes=["read:items"])],
    summary="Get items",
    description="Returns a list of items. Requires 'read:items' scope."
)
async def read_items(current_user: User = Depends(get_current_user)):
    return [{"item": "example", "user": current_user.email}]