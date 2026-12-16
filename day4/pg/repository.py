# Repository layer for handling invoice data storage and retrieval from PostgreSQL database

from database import connect_to_db



def read_invoices():
    connection = connect_to_db()
    if connection is None:
        return []
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM invoices")
            #return list of dictonaries
            rows = cursor.fetchall()
            invoices = []
            for row in rows:
                invoices.append({
                    "invoice_id": row[0],
                    "vendor": row[1],
                    "amount": row[2],
                    "status": row[3],
                    "approval": row[4]
                })
            print(invoices)
            return invoices
    except Exception as e:
        print(f"Error fetching invoices: {e}")
        return []
    finally:
        connection.close()

def write_invoices(invoice):
    connection = connect_to_db()
    if connection is None:
        return False
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "INSERT INTO invoices (invoice_id, vendor, amount, status, approval) VALUES (%s, %s, %s, %s, %s)",
                (invoice["invoice_id"], invoice["vendor"], invoice["amount"], invoice["status"], invoice["approval"])
            )
            connection.commit()
            return True
    except Exception as e:
        print(f"Error writing invoice: {e}")
        return False
    finally:
        connection.close()


def delete_invoice_by_id(invoice_id):
    connection = connect_to_db()
    if connection is None:
        return False
    try:
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM invoices WHERE invoice_id = %s", (invoice_id,))
        connection.commit()
        return True
    except Exception as e:
        print(f"Error deleting invoice: {e}")
        return False
    finally:
        connection.close()


def update_invoice_by_id(invoice_id, fields):
    allowed = ["vendor", "amount", "status", "approval"]
    fields = {k: v for k, v in fields.items() if k in allowed}
    if not fields:
        return False
    connection = connect_to_db()
    if connection is None:
        return False
    try:
        set_clause = ", ".join(f"{k} = %s" for k in fields)
        with connection.cursor() as cursor:
            cursor.execute(
                f"UPDATE invoices SET {set_clause} WHERE invoice_id = %s",
                (*fields.values(), invoice_id),
            )
        connection.commit()
        return True
    except Exception as e:
        print(f"Error updating invoice: {e}")
        return False
    finally:
        connection.close()
