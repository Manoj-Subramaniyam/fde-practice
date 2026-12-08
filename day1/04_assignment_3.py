#convert below to function

"""
## Activity 2 - Approval queue

**Practises:** a for loop, if / elif / else inside a loop, adding a new key to a dictionary, building a list with append, counting with len

### Scenario

Every invoice needs an approver, and the approver depends on the amount. Some invoices need extra attention, so the team also wants a short list of those.

### The rule

| Amount | Approver |
|-------------------------|--------------------|
| Above 500000 | Finance Controller |
| Above 100000 | Manager |
| 100000 or below | Standard Process |

This is the same rule from the multiple-decisions lesson (file 04).

### Your task

1. Start with an empty list called escalated.
2. Loop through the invoices one at a time.
3. For each invoice, work out the approver using the rule above and store it in the invoice as a new key called approver.
4. Print one line per invoice in the form: id, an arrow, then the approver.
5. If the approver is anything other than Standard Process, add that invoice's id to the escalated list.
6. When the loop is finished, print the escalated list, then print how many items it holds.

### Hint

The escalated list must be created before the loop starts. If you create it inside the loop, it resets on every pass and you will only ever see the last invoice.

### Expected result

| Invoice | Approver |
|---------|--------------------|
| INV-101 | Standard Process |
| INV-102 | Manager |
| INV-103 | Finance Controller |
| INV-104 | Standard Process |
| INV-105 | Standard Process |
| INV-106 | Manager |

Then the escalated list contains three ids: INV-102, INV-103 and INV-106. The count is 3.
"""


from multiprocessing import process


invoiceData = [
{
   "id": "INV-101",
   "vendor": "ABC Ltd",
   "amount": 85000
},
{
   "id": "INV-102",
   "vendor": "XYZ Corp",
   "amount": 142500
},
{
   "id": "INV-103",
   "vendor": "ABC Ltd",
   "amount": 550000
},
{
   "id": "INV-104",
   "vendor": "Delta Ltd",
   "amount": 25000
},
{
   "id": "INV-105",
   "vendor": "XYZ Corp",
   "amount": 47500
},
{
   "id": "INV-106",
   "vendor": "ABC Ltd",
   "amount": 120000
}

]

def process_invoices(invoiceData):
    escalated = []
    for invoice in invoiceData:
        if invoice["amount"] > 500000:
            invoice["approver"] = "Finance Controller"
        elif invoice["amount"] > 100000:
            invoice["approver"] = "Manager"
        else:
            invoice["approver"] = "Standard Process"
        if(invoice["approver"]!="Standard Process"):
            escalated.append(invoice["id"])
    return  escalated, len(escalated)
print(process_invoices(invoiceData))
#print(escalated)
#print(len(escalated))