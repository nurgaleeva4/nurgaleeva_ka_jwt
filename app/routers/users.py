from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.user import User, UserCreate
from app.models.user import User as UserModel
from app.database import get_db
from app.core.security import get_password_hash, get_current_user, require_role

router = APIRouter(prefix="/users", tags=["users"])


@router.post(
    "/",
    response_model=User,
    summary="Create new user",
    description="Register a new user with email and password. Password will be hashed before storage."
)
async def create_user(user: UserCreate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(UserModel).where(UserModel.email == user.email))
    if result.scalar_one_or_none():
        raise HTTPException(400, "Email already registered")

    hashed_password = get_password_hash(user.password)
    db_user = UserModel(email=user.email, hashed_password=hashed_password)

    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)
    return db_user


@router.get(
    "/",
    response_model=list[User],
    summary="Get all users",
    description="Returns a list of all registered users."
)
async def read_users(skip: int = 0, limit: int = 10, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(UserModel).offset(skip).limit(limit))
    return result.scalars().all()


@router.get(
    "/me",
    response_model=User,
    summary="Get current user",
    description="Returns information about the currently authenticated user. Requires valid JWT token."
)
async def read_users_me(current_user: UserModel = Depends(get_current_user)):
    return current_user


@router.get(
    "/{user_id}",
    response_model=User,
    summary="Get user by ID",
    description="Returns user information for the specified user ID."
)
async def read_user(user_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(UserModel).where(UserModel.id == user_id))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(404, "User not found")
    return user


@router.delete(
    "/{user_id}",
    summary="Delete user",
    description="Deletes a user by ID. Requires admin role."
)
async def delete_user(
        user_id: int,
        current_user: UserModel = Depends(require_role("admin")),
        db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(UserModel).where(UserModel.id == user_id))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(404, "User not found")
    await db.delete(user)
    await db.commit()
    return {"message": "User deleted"}