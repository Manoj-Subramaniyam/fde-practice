# Write load_csv.py. It reads data/expenses.csv and writes
# data/expenses.json.

#   - Use csv.DictReader.
#   - Convert id to int and amount to float inside a try/except
#     ValueError. A row that cannot be converted is skipped.
#   - Skip a row if amount is zero or negative.
#   - Skip a row if its id was already loaded (keep the FIRST one).
#   - An empty employee becomes None (JSON null). Do NOT skip it.
#     The chef will mark it INVALID later.
#   - Every loaded row gets "status": "PENDING".
#   - Write the list with json.dump (indent=2).
#   - Print a summary line.

# Each record in expenses.json looks like this:
#   {"id": 1, "employee": "Asha Raman", "category": "TRAVEL",
#    "amount": 4200.0, "status": "PENDING"}

# EXPECTED PRINTED RESULT
#   Loaded 13, skipped 3 (ids 9, 10, 5)

# Check yourself: expenses.json holds 13 records, id 7 has
# "employee": null, and ids 9 and 10 are not in the file.
import csv
import json

loaded = []
skipped_ids = []
seen_ids = set()

with open("data/expenses.csv", newline="") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        try:
            row_id = int(row["id"])
            amount = float(row["amount"])
        except ValueError:
            skipped_ids.append(row["id"])
            continue
        if amount <= 0:
            skipped_ids.append(row_id)
            continue
        if row_id in seen_ids:
            skipped_ids.append(row_id)
            continue
        seen_ids.add(row_id)
        employee = row["employee"] if row["employee"] else None
        loaded.append({
            "id": row_id,
            "employee": employee,
            "category": row["category"],
            "amount": amount,
            "status": "PENDING"
        })

with open("data/expenses.json", "w") as jsonfile:
    json.dump(loaded, jsonfile, indent=2)

print(f"Loaded {len(loaded)}, skipped {len(skipped_ids)} (ids {', '.join(map(str, skipped_ids))})")

