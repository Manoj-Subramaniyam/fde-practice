#Create models.py for the structure

#{"invoice_id": "INV-101", "vendor_name": "ABC Corp", "amount": "15000", "status": "APPROVED", "address": {"street": "123 POI Ave", "city": "New York", "state": "NY", "zip": "10001"}},

#create a model for the invoice data using Pydantic for the above json data
from pydantic import BaseModel, Field
from typing import Optional

class InvoiceAddress(BaseModel):
    street: Optional[str] = None
    city: str
    state: str
    zip: str

class Invoice(BaseModel):
    invoice_id: Optional[str] = None
    vendor_name: str = Field( min_length=1)  # vendor_name must not be empty
    amount: int = Field(gt=0)  # amount must be greater than 0
    status: str
    address: InvoiceAddress