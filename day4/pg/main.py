# Main entry point for the invoice management application
#create post, delete, put (update)

from fastapi import FastAPI, HTTPException
from service import validate_invoice,delete_invoice,update_invoice,fetch_invoices
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/invoices")
def list_invoices():
    return { "invoices": fetch_invoices() }

@app.get("/invoices/{invoice_id}")
def get_invoice(invoice_id: str):
    invoice_id = invoice_id.strip().upper()
    invoices = fetch_invoices()
    for invoice in invoices:
        if invoice.get("invoice_id") == invoice_id:
            return {"invoice": invoice}
    raise HTTPException(status_code=404, detail="Invoice not found")

@app.post("/createinvoices")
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