#  four functions. This is the ONLY file that talks
#    to PostgreSQL.

#      get_all_expenses()        list of dicts, ordered by id
#      get_expense(expense_id)   one dict, or None
#      add_expense(expense)      INSERT ... RETURNING *, returns the dict
#      delete_expense(expense_id)  True if a row was deleted, else False

# Remember: amount comes back from PostgreSQL as a Decimal. FastAPI
# turns it into a normal JSON number, and the chef can compare it with
# normal numbers.



from database import get_connection

def get_all_expenses():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM expenses ORDER BY id")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

def get_expense(expense_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM expenses WHERE id = %s", (expense_id,))
    row = cur.fetchone()
    cur.close()
    conn.close()
    return row

def add_expense(expense):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO expenses (id, employee, category, amount, status) VALUES (%s, %s, %s, %s, %s) RETURNING *",
        (expense["id"], expense["employee"], expense["category"], expense["amount"], expense["status"])
    )
    row = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return row

def delete_expense(expense_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM expenses WHERE id = %s", (expense_id,))
    deleted = cur.rowcount > 0
    conn.commit()
    cur.close()
    conn.close()
    return deleted

def update_expense(expense):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "UPDATE expenses SET employee = %s, category = %s, amount = %s, status = %s WHERE id = %s RETURNING *",
        (expense["employee"], expense["category"], expense["amount"], expense["status"], expense["id"])
    )
    row = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return row