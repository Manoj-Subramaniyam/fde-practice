# Service layer for handling invoice business logic

from repository import read_invoices, write_invoices
from models import Invoice

def validate_status(status):
    if status not in ["PENDING", "PAID"]:
        raise ValueError("Invalid status")



def validate_invoice_id(invoice_id):
    
    if not invoice_id.upper().startswith("INV-"):
        raise ValueError("Invalid invoice ID")

def validate_invoice(invoice):
    try:
        Invoice(**invoice)
    except Exception as e:
        raise ValueError(f"Invalid invoice data: {e}")
    validate_status(invoice.get("status"))
  
    validate_invoice_id(invoice.get("invoice_id"))
    write_invoices(invoice)
    return {"message": "Invoice validated and written successfully"}

def delete_invoice(invoice_id):
    invoices = read_invoices()
    invoice_to_delete = None
    for invoice in invoices:
        #if INV is not present add and check 
        if not invoice_id.upper().startswith("INV-"):
            invoice_id = "INV-" + invoice_id
        if invoice.get("invoice_id") == invoice_id:
            invoice_to_delete = invoice
            break
    if not invoice_to_delete:
        raise ValueError("Invoice not found")
    invoices.remove(invoice_to_delete)
    write_invoices(invoices)
    return {"message": "Invoice deleted successfully"}

def update_invoice(invoice_id, invoice):
    try:
        Invoice(**invoice)
    except Exception as e:
        raise ValueError(f"Invalid invoice data: {e}")
    invoices = read_invoices()
    invoice_to_update = None
    for inv in invoices:
        if not invoice_id.upper().startswith("INV-"):
            invoice_id = "INV-" + invoice_id
        if inv.get("invoice_id") == invoice_id:
            invoice_to_update = inv
            break
    if not invoice_to_update:
        raise ValueError("Invoice not found")
    validate_status(invoice.get("status"))
    invoice_to_update.update(invoice)
    write_invoices(invoices)
    return {"message": "Invoice updated successfully"}