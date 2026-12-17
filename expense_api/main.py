#  It must have no open(), no import json and no SQL.
# It only takes requests, asks the storekeeper and the chef, and replies.

#   GET    /expenses          every expense with its "approval" added
#   GET    /expenses/{id}     one expense with "approval"
#                             404 if it does not exist
#   POST   /expenses          body is an Expense (with its own id)
#                             saves it, returns it with "approval"
#                             400 if the id already exists
#                             422 automatically for a bad body
#   DELETE /expenses/{id}     200 {"deleted": id}, or 404 if missing
#   GET    /summary           the result of service.summarize(...)

from fastapi import FastAPI, HTTPException
from service import with_approval, summarize, filter_by_approval
from repository import get_all_expenses, get_expense, add_expense, delete_expense, update_expense
from models import Expense, ExpensePut

app = FastAPI()

from typing import Optional

@app.get("/expenses")
def read_expenses(approval: Optional[str] = None):
    expenses = get_all_expenses()
    if approval:
        expenses = filter_by_approval(expenses, approval)
    return [with_approval(e) for e in expenses]

@app.get("/expenses/{expense_id}")
def read_expense(expense_id: int):
    expense = get_expense(expense_id)
    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    return with_approval(expense)

@app.post("/expenses")
def create_expense(expense: Expense):
    try:
        added = add_expense(expense.model_dump())
        return with_approval(added)
    except Exception as e:
        print(e)
        raise HTTPException(status_code=400, detail="Expense with this ID already exists")

@app.delete("/expenses/{expense_id}")
def remove_expense(expense_id: int):
    if delete_expense(expense_id):
        return {"deleted": expense_id}
    raise HTTPException(status_code=404, detail="Expense not found")

@app.get("/summary")
def get_summary():
    expenses = get_all_expenses()
    return summarize(expenses)


# Add GET /expenses?approval=MANAGER_REVIEW to filter the list.
#   - Add PUT /expenses/{id} that updates employee, category, amount
#     and status with UPDATE ... WHERE id = %s (404 if no row).


@app.put("/expenses/{expense_id}")
def update_expenses(expense_id: int, expense: ExpensePut):
    existing = get_expense(expense_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Expense not found")
    updated_data = expense.model_dump()
    updated = {
        "id": expense_id,
        "employee": updated_data["employee"],
        "category": updated_data["category"],
        "amount": updated_data["amount"],
        "status": updated_data["status"]
    }
    try:
        update_expense(updated)
        return with_approval(updated)
    except Exception as e:
        print(e)
        raise HTTPException(status_code=400, detail="Failed to update expense")
