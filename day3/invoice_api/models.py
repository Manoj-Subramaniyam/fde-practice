
# An `Invoice` model with:
# - `id: int` (required)
# - `vendor: Optional[str] = None`
# - `amount: float` greater than 0
# - `status: str = "PENDING"`
from typing import Optional
from pydantic import BaseModel, Field
class Invoice(BaseModel):
    id: int
    vendor: Optional[str] = None
    amount: float = Field( gt=0)
    status: str = "PENDING"