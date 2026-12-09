# FDE Week 1

Two small FastAPI services that use a CSV file as their datastore.

| Activity | App | CSV | Purpose |
|---|---|---|---|
| `activity_1` | [main.py](activity_1/main.py) | [enrollments.csv](activity_1/enrollments.csv) | Course enrollment management |
| `activity_2` | [main.py](activity_2/main.py) | [inventory.csv](activity_2/inventory.csv) | Product inventory and stock management |

## Environment setup

Requires Python 3.10+ (Windows / PowerShell shown; use `source .venv/bin/activate` on macOS/Linux).

```powershell
# from the repo root
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt     # fastapi, uvicorn, requests
```

## Run commands

The CSV paths are relative (`"enrollments.csv"`, `"inventory.csv"`), so **start each app from inside its own folder**.

```powershell
# Activity 1: http://127.0.0.1:8000
cd activity_1
uvicorn main:app --reload

# Activity 2: use another port if Activity 1 is running
cd activity_2
uvicorn main:app --reload --port 8001
```

Interactive docs (Swagger UI) are at `/docs` on each running app.

Quick check:

```powershell
curl http://127.0.0.1:8000/enrollments?course=python
curl http://127.0.0.1:8001/products?low_stock=true
```

## Activity 1: Enrollments API

Courses and total fees: **Python 12000**, **Playwright 15000**, **FastAPI 10000**.

| Method | Path | Behaviour | Success | Errors |
|---|---|---|---|---|
| GET | `/enrollments` | List all. Optional `course`, `status`, `search` (partial, case-insensitive on `student_name`). Filters combine with AND. | 200 | |
| GET | `/enrollments/{id}` | One enrollment | 200 | 404 |
| POST | `/enrollments` | Create. Server generates the ID, status is always `Active`. Body: `student_name`, `email`, `course`, `fee_paid` | 201 | 400 |
| PUT | `/enrollments/{id}` | Replace all fields (`student_name`, `email`, `course`, `fee_paid`, `status` all required) | 200 | 400, 404 |
| PATCH | `/enrollments/{id}` | Update only supplied fields | 200 | 400, 404 |
| DELETE | `/enrollments/{id}` | Permanently remove the row | 204 | 404 |

Business rules:
- `student_name` must be non-empty.
- `email` must match a valid format and be unique across the file.
- `course` must be one of the three courses (case-insensitive; stored in canonical casing on POST).
- `fee_paid` must be a non-negative integer, no more than the course fee.
- `status` is one of `Active`, `Completed`, `Cancelled`. `Completed` requires `fee_paid` to equal the full course fee.
- A `Cancelled` enrollment cannot go back to `Active` or `Completed`.
- A PATCH that changes `course` re-validates `fee_paid` (existing or supplied) against the **new** course fee.

## Activity 2: Inventory API

| Method | Path | Behaviour | Success | Errors |
|---|---|---|---|---|
| GET | `/products` | List all. Optional `category` (exact, case-insensitive), `low_stock=true/false` | 200 | |
| GET | `/products/{id}` | One product | 200 | 404 |
| POST | `/products` | Create. Server generates the ID | 200 | 400, 409 duplicate name |
| PUT | `/products/{id}` | Replace all five editable fields | 200 | 400, 404, 409 duplicate name |
| PATCH | `/products/{id}` | Update only supplied fields | 200 | 400, 404, 409 duplicate name |
| DELETE | `/products/{id}` | Remove only when `quantity = 0` | 200 | 404, 409 stock remains |
| POST | `/products/{id}/sell` | Body `{"quantity": n}`. Subtracts stock, returns `product_id`, `sold_quantity`, `remaining_quantity`, `total_amount` | 200 | 400, 404, 409 insufficient stock (CSV untouched) |
| POST | `/products/{id}/restock` | Body `{"quantity": n}`. Adds stock, returns `product_id`, `added_quantity`, `new_quantity` | 200 | 400, 404 |

Business rules:
- `product_name` and `category` must be non-empty; `product_name` is unique case-insensitively.
- `unit_price` must be > 0 with at most two decimal places.
- `quantity` and `reorder_level` must be non-negative integers.
- A product is **low stock** when `quantity <= reorder_level`.
- Sell and restock quantities must be positive integers.

## CSV design decisions

- **CSV as the datastore.** Each request reads the whole file with `csv.DictReader`. Every write rewrites the whole file with `csv.DictWriter` (header plus all rows). This is simple and human-readable, but it is not safe for concurrent writers and does not scale. It is fine for a learning project.
- **Fixed schemas, one row per record, header row first.**
  - `enrollments.csv`: `enrollment_id, student_name, email, course, fee_paid, status`
  - `inventory.csv`: `product_id, product_name, category, unit_price, quantity, reorder_level`
- **Server-generated integer IDs.** The new ID is `max(existing id) + 1` (starting at 1 for an empty file). Using the max rather than the row count means IDs are never reused after a delete in the middle of the file.
- **Everything is a string on read.** `DictReader` returns strings, so numeric fields (`quantity`, `reorder_level`, `unit_price`) are cast with `int()`/`float()` when compared or calculated. The API validates incoming JSON types before writing.
- **Natural-key uniqueness is enforced in code**, because CSV has no constraints: `email` in Activity 1 and `product_name` (case-insensitive) in Activity 2.
- **Business rules live in small `validate_*` helpers.** They return `(bool, message)`, so POST, PUT and PATCH share the same checks.
- **Validate before write.** A request that fails validation, such as an oversell, returns an error and never touches the CSV.
- **UTF-8 with `newline=''`** on every open, which avoids blank lines on Windows.
- **Hard delete.** DELETE removes the row. Activity 2 also guards it with the `quantity = 0` rule.

## Known gaps

These are places where the current code differs from the intended spec in its docstrings:
- Activity 2: POST returns **200**, not 201, and DELETE returns **200** with a message, not 204.
- Activity 2: PUT with missing fields returns **404**, where 400 would be expected.
- Activity 1 PATCH writes the CSV without `encoding='utf-8'`.
- Paths are relative to the working directory, so running from the wrong folder gives `FileNotFoundError`.
