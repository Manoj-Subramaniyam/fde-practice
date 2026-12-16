#query the records from the database
from connection import get_connection

#connection --> cursor --> execute --> fetch
def fetch_invoices():
   with get_connection() as conn:
       with conn.cursor() as cur:
           cur.execute("SELECT * FROM invoices")
           rows = cur.fetchall()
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
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO invoices (invoice_id, vendor, amount, status, approval) VALUES (%s, %s, %s, %s, %s)",
                (invoice["invoice_id"], invoice["vendor"], invoice["amount"], invoice["status"], invoice["approval"])
            )
            row=cur.fetchone()
            print("Inserted row:", row)
        conn.commit()


insert_invoice(invoice)
print(fetch_invoices())