# Repository layer for handling invoice data storage and retrieval from JSON file

import json

INVOICES_FILE = "data/invoices.json"

def read_invoices():
    try:
        with open(INVOICES_FILE, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def write_invoices(invoices):
    with open(INVOICES_FILE, "w") as file:
        json.dump(invoices, file, indent=4)
