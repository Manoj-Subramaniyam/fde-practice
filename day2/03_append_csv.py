def read_csv(file_path):
    import csv

    data = []
    with open(file_path, mode='r', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            data.append(row)
    
    return data

def append_csv(file_path, new_data):
    import csv

    # Read existing data from the CSV file
    existing_data = read_csv(file_path)

    # Append list of new data to the existing data
    existing_data.extend(new_data)

    # Get the fieldnames from the existing data
    fieldnames = existing_data[0].keys() if existing_data else new_data[0].keys()

    # Write the updated data back to the CSV file
    with open(file_path, mode='w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(existing_data)

new_data= [
    {'invoice_id': 'INV-116', 'vendor_name': 'New Vendor', 'amount': 120000, 'status': 'PENDING'},
    {'invoice_id': 'INV-117', 'vendor_name': 'Another Vendor', 'amount': 80000, 'status': 'APPROVED'}]
append_csv('data/invoices.csv', new_data)