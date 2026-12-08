from fastapi import FastAPI
app=FastAPI()
def read_csv_file(file_path):
    with open(file_path, mode='r', newline='', encoding='utf-8') as csvfile:
        import csv
        reader = csv.DictReader(csvfile)
        data = [row for row in reader]

    return data

@app.get("/invoices")
def get_invoices():
    return read_csv_file("data/invoices.csv")

@app.get("/invoices/{id}")
def get_invoice_by_id(id: str):
    invoices = read_csv_file("data/invoices.csv")
    for invoice in invoices:
        if invoice["invoice_id"] == "INV-" + id:
            return invoice
    return {"error": "Invoice not found"}