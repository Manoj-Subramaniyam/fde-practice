#query the records from the database
from connection import get_connection

#connection --> cursor --> execute --> fetch
def fetch_invoices():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM invoices")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

print(fetch_invoices())

#insert a new record 

# write the insert query to confirm it worked
# manual or query through previous code 

invoice={
    "invoice_id": "INV-003",
    "vendor": "John three",
    "amount": 100.0,
    "status": "Pending",
    "approval": "LEAD_REVIEW"
}
def insert_invoice(invoice):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO invoices (invoice_id, vendor, amount, status, approval) VALUES (%s, %s, %s, %s, %s)",
        (invoice["invoice_id"], invoice["vendor"], invoice["amount"], invoice["status"], invoice["approval"])
    )
    conn.commit()
    cur.close()
    conn.close()

insert_invoice(invoice)
print(fetch_invoices())