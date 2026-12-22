# Models for representing invoice data
from pydantic import BaseModel, Field, field_validator
from typing import Optional

#add not blank validation for vendor_name
class Invoice(BaseModel):
    invoice_id: Optional[str] = None
    vendor_name: str 
    amount: float = Field(gt=0)
    status: str

    @field_validator("vendor_name")
    @classmethod
    def vendor_not_blank(cls, v):
        if not v.strip():
            raise ValueError("Vendor name must not be empty")
        return v.strip()