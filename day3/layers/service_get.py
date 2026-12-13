#Create service layer for fetching the address detailed based on invoice id
#- including validation
import json
from pathlib import Path

invoice_path = Path(__file__).parent / "data" / "invoices.json"
def get_invoice_list():
    with open(invoice_path, "r") as f:
        return json.load(f)

def get_invoice_by_id(invoice_id: str):
    invoices = get_invoice_list()
    for invoice in invoices:
        if invoice["invoice_id"] == "INV-" + invoice_id:
            return invoice
    return None

def get_address_by_invoice_id(invoice_id: str):
    invoice = get_invoice_by_id(invoice_id)
    if invoice is None:
        raise ValueError("Invoice not found")
    return invoice.get("address", None)
