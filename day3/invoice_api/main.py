# `main.py` imports from the other three files and never opens a file itself.

# | Method and path | What it does | Replies |
# |---|---|---|
# | `GET /invoices` | returns all invoices, each with an `approval` field added by the chef | 200 |
# | `GET /invoices/{id}` | one invoice with its `approval` | 200, or **404** if missing |
# | `POST /invoices` | takes an `Invoice` body (with its own id) and saves it | 200 with the new invoice, or **422** (automatic) for a bad body. Bonus: **400** if that id already exists |
# | `DELETE /invoices/{id}` | removes one invoice and saves | 200, or **404** if missing |

from fastapi import FastAPI, HTTPException
from repository import load_invoices, save_invoices
from service import determine_approval, find_invoice, validate_invoice

app = FastAPI()

@app.get("/invoices")
def get_invoices():
    invoices = load_invoices()
    for invoice in invoices:
        invoice["approval"] = determine_approval(invoice)
    return invoices

@app.get("/invoices/{invoice_id}")
def get_invoice(invoice_id: int):
    invoices = load_invoices()
    invoice = find_invoice(invoices, invoice_id)
    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")
    invoice["approval"] = determine_approval(invoice)
    return invoice

# Create a new invoice 
#return 201 and message as Invoice created successfully
@app.post("/invoices", status_code=201)
def create_invoice(invoice: dict):
    invoices = load_invoices()
    if not validate_invoice(invoice):
        raise HTTPException(status_code=422, detail="Invalid invoice data")
    if find_invoice(invoices, invoice["id"]):
        raise HTTPException(status_code=400, detail="Invoice with this ID already exists")
    invoices.append(invoice)
    save_invoices(invoices)
    #invoice["approval"] = determine_approval(invoice)
    return {"detail": "Invoice created successfully"}

@app.delete("/invoices/{invoice_id}")
def delete_invoice(invoice_id: int):
    invoices = load_invoices()
    invoice = find_invoice(invoices, invoice_id)
    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")
    invoices.remove(invoice)
    save_invoices(invoices)
    return {"detail": "Invoice deleted"}    
