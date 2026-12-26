import sqlite3                     # talks to the database

# Takes SQL, gives back the column headings and the rows
def run_query(sql):
    # mode=ro means "read-only": nothing can be changed
    connection = sqlite3.connect("file:hospital.db?mode=ro", uri=True)
    try:
        cursor = connection.execute(sql)              # run the SQL
        columns = [item[0] for item in cursor.description]  # headings
        rows = cursor.fetchmany(100)                  # at most 100 rows
        return columns, rows
    finally:
        connection.close()         # always close, even after an error

# Test, used only when you run this file directly
if __name__ == "__main__":
    print(run_query("SELECT COUNT(*) FROM patients"))

    try:
        run_query("DELETE FROM patients")             # try to delete
    except sqlite3.OperationalError as error:
        print("Blocked:", error)