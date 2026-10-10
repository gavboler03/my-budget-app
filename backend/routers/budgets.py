from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from models import User
from sqlalchemy import select
from schemas import BudgetBase
from crud import get_all_budgets

router = APIRouter(prefix="/budgets", tags=["Budgets"])

@router.get("/", response_model=list[BudgetBase])
async def get_budgets(db: AsyncSession = Depends(get_db)):
    return await get_all_budgets(db)
