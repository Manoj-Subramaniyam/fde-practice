from fastapi import FastAPI, HTTPException
app=FastAPI()
def read_csv_file(file_path):
    with open(file_path, mode='r', newline='', encoding='utf-8') as csvfile:
        import csv
        reader = csv.DictReader(csvfile)
        data = [row for row in reader]  
        
    return data

@app.delete("/invoices/{id}")
def delete_invoice_by_id(id: str):
    invoices = read_csv_file("data/invoices.csv")
    # Filter out the invoice with the specified ID
    updated_invoices = []
    for invoice in invoices:
        if invoice["invoice_id"] != "INV-" + id:
            updated_invoices.append(invoice)
    
    if len(updated_invoices) == len(invoices):
        #return 404 response code with message id not found
        
        raise HTTPException(status_code=404, detail="Invoice not found")

    # Write the updated data back to the CSV file
    fieldnames = updated_invoices[0].keys() if updated_invoices else invoices[0].keys()
    with open("data/invoices.csv", mode='w', newline='', encoding='utf-8') as csvfile:
        import csv
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(updated_invoices)

    return {"message": "Invoice deleted successfully."}
