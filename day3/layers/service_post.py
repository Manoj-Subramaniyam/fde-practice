#Create service layer for creating new invoice including validation


def write_invoice_to_json(invoice: dict):
    import json
    validate_invoice(invoice)  # Validate the invoice before writing
    with open("invoices.json", "a") as f:
        json.dump(invoice, f)
        f.write("\n")
def read_invoices_from_json():
    import json
    try:
        with open("invoices.json", "r") as f:
            invoices = [json.loads(line) for line in f]
    except FileNotFoundError:
        invoices = []
    return invoices
#if Invoice id is not provided, create a new one with INV- prefix and a unique number appended,
#  number should max+1 of existing invoice ids
def generate_new_invoice_id():
    import json
    invoices = read_invoices_from_json()
    max_id = 0
    for invoice in invoices:
        invoice_id = invoice.get("invoice_id", "")
        if invoice_id.startswith("INV-"):
            try:
                num = int(invoice_id.split("-")[1])
                if num > max_id:
                    max_id = num
            except ValueError:
                continue
    return f"INV-{max_id + 1}"

#Function to validate invoice id and add INV- prefix if not present
#It is optional to have the INV- prefix, but if not present, it will be added
def validate_invoice_id(invoice_id: str):
    #Already exisitng invoid id should throw error
    invoices = read_invoices_from_json()
    for invoice in invoices:
        if invoice.get("invoice_id") == invoice_id.upper():
            raise ValueError("Invoice ID already exists")
        elif invoice.get("invoice_id") =="INV-"+invoice_id:
            raise ValueError("Invoice ID already exists")
    if not invoice_id or not isinstance(invoice_id, str):
        invoice_id = generate_new_invoice_id()
    if not invoice_id.startswith("INV-"):
        invoice_id = "INV-" + invoice_id
    return invoice_id


def validate_vendor_name(vendor_name: str):
    if not vendor_name or not isinstance(vendor_name, str):
        raise ValueError("Invalid vendor name")
    return vendor_name

def validate_amount(amount: float):
    if not isinstance(amount, (int, float)) or amount <= 0:
        raise ValueError("Invalid amount")
    return amount

#case insensitive comaprision
def validate_status(status: str):
    valid_statuses = ["PENDING", "PAID", "CANCELLED"]
    if status.upper() not in valid_statuses:
        raise ValueError(f"Invalid status. Must be one of {valid_statuses}")
    return status.upper()

#"address": {"street": "123 POI Ave", "city": "New York", "state": "NY", "zip": "10001"}
#street is optional, but city, state, and zip are required. Validate the address fields accordingly.
def validate_address(address: dict):
    if not isinstance(address, dict):
        raise ValueError("Address must be a dictionary")
    
    # Validate required fields
    required_fields = ["city", "state", "zip"]
    for field in required_fields:
        if field not in address or not address[field]:
            raise ValueError(f"Missing or empty required address field: {field}")
    
    # Validate optional street field
    if "street" in address and not isinstance(address["street"], str):
        raise ValueError("Street must be a string if provided")
    
    return address

#Since the invoice id is optional, validate it only if it is provided and add the INV- prefix if missing
def validate_invoice(invoice: dict):
    try:
        if "invoice_id" in invoice:
            invoice["invoice_id"] = validate_invoice_id(invoice.get("invoice_id"))
        invoice["vendor_name"] = validate_vendor_name(invoice.get("vendor_name"))
        invoice["amount"] = validate_amount(invoice.get("amount"))
        invoice["status"] = validate_status(invoice.get("status"))
        #address validation
        invoice["address"] = validate_address(invoice.get("address"))
    except ValueError as e:
        raise ValueError(f"Invoice validation error: {e}")
    return invoice