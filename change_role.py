import asyncio
from sqlalchemy import select
from app.database import AsyncSessionLocal
from app.models.user import User, UserRole

async def change_role():
    async with AsyncSessionLocal() as db:
        result = await db.execute(select(User).where(User.email == "kristina@example.com"))
        user = result.scalar_one_or_none()
        if user:
            user.role = UserRole.ADMIN
            await db.commit()
            print(f"Role for {user.email} changed to: {user.role}")
        else:
            print("User not found")

asyncio.run(change_role())