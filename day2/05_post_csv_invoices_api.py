from fastapi import FastAPI
app=FastAPI()
def read_csv_file(file_path):
    with open(file_path, mode='r', newline='', encoding='utf-8') as csvfile:
        import csv
        reader = csv.DictReader(csvfile)
        data = [row for row in reader]

    return data

new_data= {'invoice_id': 'INV-116', 'vendor_name': 'New Vendor', 'amount': 120000, 'status': 'PENDING'}


@app.post("/invoices")
def post_invoices(new_data: dict):
    import csv

    # Read existing data from the CSV file
    existing_data = read_csv_file("data/invoices.csv")

    # Append the new invoice (a single dict) to the existing rows
    existing_data.append(new_data)

    # Get the fieldnames from the first row
    fieldnames = existing_data[0].keys()

    # Write the updated data back to the CSV file
    with open("data/invoices.csv", mode='w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(existing_data)

    #Confirm the .csv is appended with new recorded
    new_invoices = read_csv_file("data/invoices.csv")
    if len(new_invoices) == len(existing_data):
        #return {"message": "Invoices appended successfully."}
        return new_invoices
    else:
        return {"error": "Failed to append invoices."}

