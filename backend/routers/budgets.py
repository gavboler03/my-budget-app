from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from models import Budget
from sqlalchemy import select
from schemas import BudgetBase
from crud import get_all_budgets

router = APIRouter(prefix="/budgets", tags=["Budgets"])

@router.get("/", response_model=list[BudgetBase])
async def get_budgets(db: AsyncSession = Depends(get_db)):
    return await get_all_budgets(db)

@router.get("/{budget_id}", response_model=BudgetBase)
async def get_budget(budget_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Budget).where(Budget.id == budget_id))
    budget = result.scalar_one_or_none()
    if budget is None:
        raise HTTPException(status_code=404, detail="User not found")

