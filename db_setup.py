# db_setup.py
import sqlite3

# Connect to database (creates if not exists)
conn = sqlite3.connect("departments.db")
c = conn.cursor()

# Create table
c.execute('''CREATE TABLE IF NOT EXISTS departments (
                Department_ID TEXT PRIMARY KEY,
                Manager_Name TEXT,
                EPF_Number INTEGER
            )''')

# Insert sample data (only if table is empty)
c.execute("SELECT COUNT(*) FROM departments")
if c.fetchone()[0] == 0:
    data = [
        ("HR", "Maneth", 2457),
        ("Stores", "Swarna Ekanayake", None),
        ("Technical", "rgrg", 23),
        ("Sample", "Malani Fernando", None),
        ("Planning", "Dinith Sujeewa", None),
        ("Quality", "Sisira Kumara", None),
        ("Cutting", "Kalana Dilruksha", None),
        ("Production", "Menaka Chathuranga", None),
        ("IE", "Dulan Jayathilaka", None),
        ("Engineering", "Sahan Asanga", None),
        ("Finishing", "Ravinath Perera", None),
    ]
    c.executemany("INSERT INTO departments VALUES (?, ?, ?)", data)

conn.commit()
conn.close()
