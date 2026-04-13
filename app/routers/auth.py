from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import timedelta, datetime
from pydantic import BaseModel
from app import schemas
from app.models.user import User as UserModel
from app.models.refresh_token import RefreshToken
from app.database import get_db
from app.core.security import verify_password, create_access_token, create_refresh_token, decode_token
from app.config import settings
from app.core.logger import logger

router = APIRouter(tags=["authentication"])


class RefreshRequest(BaseModel):
    refresh_token: str


@router.post(
    "/token",
    response_model=schemas.Token,
    summary="Login and get tokens",
    description="Authenticate user with email and password. Returns access token and refresh token."
)
async def login(
        form_data: OAuth2PasswordRequestForm = Depends(),
        db: AsyncSession = Depends(get_db)
):
    logger.info(f"Login attempt for user: {form_data.username}")

    result = await db.execute(select(UserModel).where(UserModel.email == form_data.username))
    user = result.scalar_one_or_none()

    if not user or not verify_password(form_data.password, user.hashed_password):
        logger.warning(f"Failed login attempt for user: {form_data.username}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    logger.info(f"Successful login for user: {user.email}")

    access_token_expires = timedelta(minutes=settings.access_token_expire_minutes)
    access_token = create_access_token(
        data={"sub": user.email, "scopes": user.scopes},
        expires_delta=access_token_expires
    )

    refresh_token_expires = timedelta(days=7)
    refresh_token = create_refresh_token(
        data={"sub": user.email},
        expires_delta=refresh_token_expires
    )

    db_refresh_token = RefreshToken(
        token=refresh_token,
        user_id=user.id,
        expires_at=datetime.utcnow() + refresh_token_expires
    )
    db.add(db_refresh_token)
    await db.commit()

    return {"access_token": access_token, "refresh_token": refresh_token, "token_type": "bearer"}


@router.post(
    "/refresh",
    response_model=schemas.Token,
    summary="Refresh access token",
    description="Use refresh token to get a new access token without re-authenticating."
)
async def refresh_token(
        request: RefreshRequest,
        db: AsyncSession = Depends(get_db)
):
    payload = decode_token(request.refresh_token)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid refresh token")

    email = payload.get("sub")
    if not email:
        raise HTTPException(status_code=401, detail="Invalid refresh token")

    result = await db.execute(select(RefreshToken).where(RefreshToken.token == request.refresh_token))
    stored_token = result.scalar_one_or_none()

    if not stored_token or stored_token.expires_at < datetime.utcnow():
        raise HTTPException(status_code=401, detail="Refresh token expired or invalid")

    result = await db.execute(select(UserModel).where(UserModel.email == email))
    user = result.scalar_one_or_none()

    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    access_token_expires = timedelta(minutes=settings.access_token_expire_minutes)
    new_access_token = create_access_token(
        data={"sub": user.email, "scopes": user.scopes},
        expires_delta=access_token_expires
    )

    return {"access_token": new_access_token, "refresh_token": request.refresh_token, "token_type": "bearer"}