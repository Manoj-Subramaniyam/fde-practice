def read_csv(file_path):

    import csv

   
    with open(file_path, mode='r', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        sum=0
        for row in reader:
            try:
                if float(row['amount']) > 50000 and 'a' in row['vendor_name'].lower():
                    sum += float(row['amount'])
            except (ValueError, KeyError):
                print(f"Error processing row: {row}. Skipping this row.")
            
    
    return  sum
print(read_csv('data/invoices.csv'))

