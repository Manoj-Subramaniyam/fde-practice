# Models for representing invoice data
from pydantic import BaseModel, Field, field_validator
from typing import Optional

class Invoice(BaseModel):
    invoice_id: Optional[str] = None
    vendor: str
    amount: float = Field(gt=0)
    status: str

    @field_validator("vendor")
    @classmethod
    def vendor_not_blank(cls, v):
        if not v.strip():
            raise ValueError("Vendor must not be empty")
        return v.strip()