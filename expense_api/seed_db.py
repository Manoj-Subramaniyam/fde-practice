# read data/expenses.json and INSERT each record into the
#    expenses table. Use %s placeholders. Never build SQL with an
#    f-string. Running it twice should not create duplicates (clear
#    the table first, or skip rows that already exist).

import json
from database import get_connection

with open("data/expenses.json") as f:
    expenses = json.load(f)

conn = get_connection()
cur = conn.cursor()
cur.execute("DELETE FROM expenses")
for e in expenses:
    cur.execute(
        "INSERT INTO expenses (id, employee, category, amount, status) VALUES (%s, %s, %s, %s, %s) ON CONFLICT (id) DO NOTHING",
        (e["id"], e["employee"], e["category"], e["amount"], e["status"])
    )
conn.commit()
cur.close()
conn.close()