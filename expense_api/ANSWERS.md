1. Why is a missing employee split between the form and the chef?
The form (Pydantic) only checks that the data is the right type and shape, and an empty employee is allowed there.
The chef (service.py) decides business rules, so it is the one that marks the row INVALID.

2. If we moved to another database, which files change?
    Only database.py and repository.py would change, because they are the only files that talk to the database.


3. Why use 'WHERE id = %s' with a tuple instead of an f-string?
The database treats the value only as data, so nobody can sneak in harmful SQL (SQL injection).
An f-string pastes the value straight into the SQL, which makes that attack possible.
