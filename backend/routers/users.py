from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from schemas import UserBase
from database import get_db
from crud import get_all_users
from models import User
from sqlalchemy import select

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/", response_model=list[UserBase])
async def get_users(
    db: AsyncSession = Depends(get_db), 
):
    return await get_all_users(db)

@router.get("/", response_model=UserBase)
async def get_user_by_username(username: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.username == username))
    user = result.scalar_one_or_none()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
