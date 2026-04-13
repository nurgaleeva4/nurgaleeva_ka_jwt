from fastapi import APIRouter, Depends, Security
from app.core.security import get_current_user
from app.models.user import User as UserModel

router = APIRouter(prefix="/items", tags=["items"])

@router.get("/", dependencies=[Security(get_current_user, scopes=["read:items"])])
async def read_items(current_user: UserModel = Depends(get_current_user)):
    return [{"item": "example", "user": current_user.email}]
@router.post("/", dependencies=[Depends(get_current_user)])
async def create_item(current_user: UserModel = Depends(get_current_user)):
    return {"message": f"Item created by {current_user.email}"}

@router.get("/admin", dependencies=[Depends(get_current_user)])
async def admin_items(current_user: UserModel = Depends(get_current_user)):
    return {"message": "Admin access granted", "user": current_user.email}