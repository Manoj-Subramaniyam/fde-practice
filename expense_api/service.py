# Write service.py. No file access, no database, no FastAPI in this file.

#   determine_approval(expense)
#       takes one expense dict, returns one of
#       INVALID, FINANCE_REVIEW, MANAGER_REVIEW, AUTO_APPROVE.
#       It must RETURN the value, not print it.

#   with_approval(expense)
#       returns a copy of the dict with an "approval" key added.

#   summarize(expenses)
#       takes a list of expense dicts and returns:
#         {
#           "total_claims": <int>,
#           "total_amount": <float, rounded to 2 decimals>,
#           "by_approval": {"AUTO_APPROVE": n, "MANAGER_REVIEW": n,
#                           "FINANCE_REVIEW": n, "INVALID": n},
#           "by_category": {"TRAVEL": amount, "MEALS": amount, ...}
#         }
#       (by_category holds the sum of amounts for each category.)

def determine_approval(expense):
    if not expense.get("employee"):
        return "INVALID"
    if expense["amount"] > 50000:
        return "FINANCE_REVIEW"
    if expense["amount"] >= 10000:
        return "MANAGER_REVIEW"
    #category EQUIPMENT and amount 5000 or more                               MANAGER_REVIEW
    if expense["category"].upper() == "EQUIPMENT" and expense["amount"] >= 5000:
        return "MANAGER_REVIEW"
    return "AUTO_APPROVE"

def with_approval(expense):
    result = expense.copy()
    result["approval"] = determine_approval(expense)
    return result

def summarize(expenses):
    summary = {
        "total_claims": len(expenses),
        "total_amount": round(sum(e["amount"] for e in expenses), 2),
        "by_approval": {"AUTO_APPROVE": 0, "MANAGER_REVIEW": 0,
                        "FINANCE_REVIEW": 0, "INVALID": 0},
        "by_category": {}
    }
    for e in expenses:
        approval = determine_approval(e)
        summary["by_approval"][approval] += 1
        category = e["category"]
        summary["by_category"][category] = summary["by_category"].get(category, 0) + e["amount"]
    return summary

#case insensitive approval filter
def filter_by_approval(expenses, approval):
    approval_upper = approval.upper()
    return [e for e in expenses if determine_approval(e) == approval_upper]

