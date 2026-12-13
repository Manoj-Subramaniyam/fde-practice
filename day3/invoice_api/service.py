# Write these functions. No file access, no FastAPI inside this file.

# - `determine_approval(invoice)` returns one of the four approval strings. It must **return** the value, not print it.
# - `find_invoice(invoices, invoice_id)` returns the matching invoice or `None`.
# Check in this order:

# 1. No vendor: `INVALID`
# 2. amount **greater than 100000**: `FINANCE_REVIEW`
# 3. amount **25000 or more**: `MANAGER_REVIEW`
# 4. anything else: `STANDARD`
from models import Invoice

def determine_approval(invoice):
    if not invoice.get("vendor"):
        return "INVALID"
    if invoice["amount"] > 100000:
        return "FINANCE_REVIEW"
    if invoice["amount"] >= 25000:
        return "MANAGER_REVIEW"
    return "STANDARD"

def find_invoice(invoices, invoice_id):
    for invoice in invoices:
        if invoice["id"] == invoice_id:
            return invoice
    return None

def validate_invoice(invoice):
    try:
        Invoice(**invoice)
        return True
    except:
        return False
