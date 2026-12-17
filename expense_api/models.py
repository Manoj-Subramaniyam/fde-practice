    # Write models.py with a Pydantic model called Expense:

    #   id        int, required
    #   employee  optional text, default None
    #   category  text, required
    #   amount    number, must be greater than 0
    #   status    text, default "PENDING"

    # Quick proof (put it in a scratch file, do not submit it):
    #   Expense(id=1, employee="Asha", category="TRAVEL", amount="4200")
    #       -> works, amount becomes 4200.0
    #   Expense(id=2, category="MEALS", amount="abc")
    #       -> error: not a valid number
    #   Expense(id=3, category="MEALS", amount=-5)
    #       -> error: must be greater than 0
    # Use Literal["TRAVEL", "MEALS", "EQUIPMENT", "TRAINING"] for
    #     category in the model
from pydantic import BaseModel, Field, condecimal
from typing import Optional, Literal

class Expense(BaseModel):
    id: int
    employee: Optional[str] = None
    category: Literal["TRAVEL", "MEALS", "EQUIPMENT", "TRAINING"]
    amount: float = Field(gt=0)
    status: str = "PENDING"

class ExpensePut(BaseModel):
    employee: Optional[str] = None
    category: Literal["TRAVEL", "MEALS", "EQUIPMENT", "TRAINING"]
    amount: float = Field(gt=0)
    status: str = "PENDING"