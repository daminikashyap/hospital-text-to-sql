import sqlglot               # a library that reads and understands SQL
from sqlglot import exp      # names for the kinds of SQL parts

# The only tables anyone is allowed to see
ALLOWED_TABLES = {"patients", "doctors", "appointments", "bills"}

# Remove the ``` marks the AI sometimes adds
def clean_sql(text):
    return text.replace("```sql", "").replace("```", "").strip()

# The guard: answers True (safe) or False (not safe)
def is_safe(sql):
    try:
        statements = sqlglot.parse(sql, read="sqlite")   # read the SQL
    except sqlglot.errors.SqlglotError:
        return False                  # can't understand it, so block it

    # Allow only ONE instruction, and it must only read data
    if len(statements) != 1 or not isinstance(statements[0], exp.Query):
        return False

    # Every table it touches must be on our allowed list
    for table in statements[0].find_all(exp.Table):
        if table.name.lower() not in ALLOWED_TABLES:
            return False
    return True

# A small test, used only when you run this file directly
if __name__ == "__main__":
    print(is_safe("SELECT COUNT(*) FROM patients;"))
    print(is_safe("DELETE FROM patients;"))
    print(is_safe("SELECT 1; DROP TABLE patients;"))