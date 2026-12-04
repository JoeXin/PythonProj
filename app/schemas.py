from pydantic import BaseModel, Field

class ExpenseIn(BaseModel):
    title: str = Field(min_length=1, max_length=50)
    amount: float = Field(gt=0)
    category: str = "其他"
    payer: str = Field(min_length=1)
    note: str | None = None

class LoginIn(BaseModel):
    username: str
    password: str