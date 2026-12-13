#write json from csv by skipping the last row of csv file
import csv
import json

csv_file_path = 'data/invoices.csv'
json_file_path = 'data/invoicesfiltered.json'

with open(csv_file_path, 'r') as csv_file:
    csv_reader = csv.DictReader(csv_file)
    data = list(csv_reader)[:-1]  # Skip the last row

with open(json_file_path, 'w') as json_file:
    json.dump(data, json_file)
