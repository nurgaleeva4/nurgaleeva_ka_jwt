from fastapi import FastAPI
from app.database import engine, Base
from app.routers import users_router
print(f"users_router imported: {users_router}")

app = FastAPI(title="JWT Auth Lab")

@app.on_event("startup")
async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(users_router)
print(f"After include_router, routes: {[route.path for route in app.routes]}")

@app.get("/")
async def root():
    return {"message": "Hello, JWT!"}