# Models for representing invoice data
from pydantic import BaseModel, Field
from typing import Optional

class Invoice(BaseModel):
    invoice_id: Optional[str] = None
    vendor_name: str
    amount: float = Field(gt=0)
    status: str