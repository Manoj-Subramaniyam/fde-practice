# Only this file may use `open()` or the `json` module.

# - `load_invoices()` reads `data/invoices.json` and returns a list of dicts. If the file does not exist, return an empty list.
# - `save_invoices(invoices)` writes the list back to the file with `indent=2`.
import json

def load_invoices():
    try:
        with open("data/invoices.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_invoices(invoices):
    with open("data/invoices.json", "w") as f:
        json.dump(invoices, f, indent=2)
