#nvoke the api call 

#get_address_by_invoice_id(invoice_id)

from fastapi import FastAPI, HTTPException
from pydantic_core import ValidationError
from service_get import get_address_by_invoice_id
from service_post import validate_invoice
from models import Invoice
app=FastAPI()

@app.get("/invoices/{invoice_id}/address")
def read_address(invoice_id: str):
    try:
        address = get_address_by_invoice_id(invoice_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="Invoice not found")
    if address is None:
        raise HTTPException(status_code=404, detail="Address not found")
    return address

    #Update main.py to invoke the api call create_invoice(invoice)

@app.post("/invoices",status_code=201)
def create_invoice(invoice: Invoice):
    try:
        validated_invoice = invoice.dict()
        # Validate the invoice data using the service layer function
        validate_invoice(validated_invoice)
        # Here you can add logic to save the validated invoice to a json file or perform other actions
        return {"message": "Invoice created successfully", "invoice": validated_invoice}
    except ValidationError as e:
        raise HTTPException(status_code=400, detail=e.errors())