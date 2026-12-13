# Main entry point for the invoice management application
#create post, delete, put (update)

from fastapi import FastAPI, HTTPException
from service import validate_invoice,delete_invoice,update_invoice

app = FastAPI()

@app.post("/invoices")
def create_invoice(invoice: dict):
    try:
        validate_invoice(invoice)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return {"message": "Invoice created successfully"}

@app.delete("/invoices/{invoice_id}")
def delete_invoice_endpoint(invoice_id: str):
    try:
        delete_invoice(invoice_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return {"message": "Invoice deleted successfully"}

@app.put("/invoices/{invoice_id}")
def update_invoice_endpoint(invoice_id: str, invoice: dict):
    try:
        update_invoice(invoice_id, invoice)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return {"message": "Invoice updated successfully"}