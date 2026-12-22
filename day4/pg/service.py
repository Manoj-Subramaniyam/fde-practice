# Service layer for handling invoice business logic

from repository import read_invoices, write_invoices, delete_invoice_by_id, update_invoice_by_id
from models import Invoice


def normalize_invoice_id(invoice_id):
    invoice_id = invoice_id.strip().upper()
    return invoice_id if invoice_id.startswith("INV-") else "INV-" + invoice_id

def determine_approval(amount):
    if amount > 100000:
        return "FINANCE_REVIEW"
    if amount >= 25000:
        return "MANAGER_REVIEW"
    return "STANDARD"

def validate_status(status):
    if status.upper() not in ["PENDING", "PAID"]:
        raise ValueError("Invalid status")


def fetch_invoices():
    return read_invoices()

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
    invoice["approval"] = determine_approval(invoice["amount"])
    if not write_invoices(invoice):
        raise ValueError("Failed to save invoice (duplicate ID or database error)")
    return {"message": "Invoice validated and written successfully"}

def delete_invoice(invoice_id):
    invoice_id = normalize_invoice_id(invoice_id)
    if not any(i.get("invoice_id") == invoice_id for i in read_invoices()):
        raise ValueError("Invoice not found")
    if not delete_invoice_by_id(invoice_id):
        raise ValueError("Failed to delete invoice")
    return {"message": "Invoice deleted successfully"}

def update_invoice(invoice_id, invoice):
    invoice_id = normalize_invoice_id(invoice_id)
    if not any(i.get("invoice_id") == invoice_id for i in read_invoices()):
        raise ValueError("Invoice not found")
    if "status" in invoice:
        validate_status(invoice["status"])
    if "amount" in invoice:
        invoice["approval"] = determine_approval(invoice["amount"])
    if not update_invoice_by_id(invoice_id, invoice):
        raise ValueError("Failed to update invoice")
    return {"message": "Invoice updated successfully"}