import sqlite3

conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

cursor.execute("CREATE TABLE students (name TEXT, score INTEGER)")
cursor.execute("INSERT INTO students VALUES ('Asha', 60)")
cursor.execute("INSERT INTO students VALUES ('Ravi', 35)")

typed = "x' OR '1'='1"

bad = f"SELECT * FROM students WHERE name = '{typed}'"
print(bad)
print(cursor.execute(bad).fetchall())

good = cursor.execute("SELECT * FROM students WHERE name = ?", (typed,))
print(good.fetchall())