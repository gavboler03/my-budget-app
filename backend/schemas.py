from pydantic import BaseModel, EmailStr, Field
from typing import Optional


class RegisterRequest(BaseModel):
    username: str
    email: EmailStr
    password: str

class LoginRequest(BaseModel):
    username: str
    password: str

class UserBase(BaseModel):
    username: str
    email: EmailStr

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    password: Optional[str] = None

class LineItemBase(BaseModel):
    title: str
    amount: float

class LineItemCreate(LineItemBase):
    title: str

class BudgetBase(BaseModel):
    title: str
    description: str
    balance: float

class BudgetCreate(BudgetBase):
    title: str
    description: str
    line_items: list[LineItemCreate] = Field(default_factory=list)
