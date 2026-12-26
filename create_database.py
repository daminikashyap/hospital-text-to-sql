# ---------- PART 1: Get the tools ----------
import random                          # picks things by chance
import sqlite3                         # talks to a SQLite database
from datetime import date, timedelta   # works with days and gaps between days

random.seed(42)                        # same "random" data on every run
connection = sqlite3.connect("hospital.db")   # open or create the database file

# ---------- PART 2: Make 4 empty tables ----------
connection.executescript("""
-- Delete old tables to start fresh
DROP TABLE IF EXISTS bills;
DROP TABLE IF EXISTS appointments;
DROP TABLE IF EXISTS doctors;
DROP TABLE IF EXISTS patients;

CREATE TABLE patients (
    patient_id INTEGER PRIMARY KEY,   -- unique number for each patient
    name TEXT, age INTEGER, gender TEXT, city TEXT
);
CREATE TABLE doctors (
    doctor_id INTEGER PRIMARY KEY,
    name TEXT, department TEXT
);
CREATE TABLE appointments (
    appointment_id INTEGER PRIMARY KEY,
    patient_id INTEGER REFERENCES patients(patient_id),  -- which patient
    doctor_id INTEGER REFERENCES doctors(doctor_id),     -- which doctor
    appointment_date TEXT
);
CREATE TABLE bills (
    bill_id INTEGER PRIMARY KEY,
    appointment_id INTEGER REFERENCES appointments(appointment_id),  -- which visit
    amount INTEGER, status TEXT
);
""")

# ---------- PART 3: Fill the tables with made-up data ----------
departments = ["Cardiology", "Neurology", "Orthopedics", "Pediatrics"]
cities = ["Hyderabad", "Warangal", "Vijayawada", "Bengaluru"]

for i in range(1, 9):                  # 8 doctors (i goes from 1 to 8)
    connection.execute(
        "INSERT INTO doctors VALUES (?, ?, ?)",   # ? marks are blanks to fill
        (i, f"Doctor {i}", departments[(i - 1) % 4]),  # departments take turns
    )

for i in range(1, 201):                # 200 patients
    connection.execute(
        "INSERT INTO patients VALUES (?, ?, ?, ?, ?)",
        (i, f"Patient {i}", random.randint(1, 90),     # age 1 to 90
         random.choice(["Male", "Female"]), random.choice(cities)),
    )

for i in range(1, 1001):               # 1000 visits and their bills
    visit_date = date(2026, 1, 1) + timedelta(days=random.randint(0, 359))
    connection.execute(
        "INSERT INTO appointments VALUES (?, ?, ?, ?)",
        (i, random.randint(1, 200), random.randint(1, 8), visit_date.isoformat()),
    )
    connection.execute(
        "INSERT INTO bills VALUES (?, ?, ?, ?)",
        (i, i, random.randint(500, 5000), random.choice(["Paid", "Pending"])),
    )

# ---------- PART 4: Save and check ----------
connection.commit()                    # save everything

for table in ["patients", "doctors", "appointments", "bills"]:
    count = connection.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    print(table, count)                # show the table name and row count

connection.close()                     # close the database