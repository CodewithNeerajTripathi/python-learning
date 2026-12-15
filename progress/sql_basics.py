import sqlite3

conn = sqlite3.connect("school.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    grade INTEGER,
    score INTEGER
)
""")

cursor.execute("SELECT COUNT(*) FROM students")
count = cursor.fetchone()[0]

if count == 0:
    cursor.execute("INSERT INTO students (name, grade, score) VALUES (?, ?, ?)", ("Asha", 5, 60))
    cursor.execute("INSERT INTO students (name, grade, score) VALUES (?, ?, ?)", ("Ravi", 5, 35))
    cursor.execute("INSERT INTO students (name, grade, score) VALUES (?, ?, ?)", ("Meera", 6, 80))

conn.commit()

cursor.execute("SELECT name, score FROM students")
rows = cursor.fetchall()

for row in rows:
    print(row)

cursor.execute("SELECT name, score FROM students WHERE grade = ?", (5,))
print(cursor.fetchall())

cursor.execute("SELECT name, score FROM students WHERE score > ?", (50,))
print(cursor.fetchall())

cursor.execute("SELECT name, score FROM students WHERE grade = ? OR score > ?", (5, 50))
print(cursor.fetchall())

cursor.execute("SELECT name, score FROM students ORDER BY score DESC")
print(cursor.fetchall())

cursor.execute("SELECT name, score FROM students ORDER BY score DESC LIMIT 1")
print(cursor.fetchall())

cursor.execute("SELECT DISTINCT grade FROM students")
print(cursor.fetchall())

cursor.execute("UPDATE students SET score = ? WHERE name = ?", (45, "Ravi"))
conn.commit()
cursor.execute("SELECT name, score FROM students")
print(cursor.fetchall())

cursor.execute("INSERT INTO students (name, grade, score) VALUES (?, ?, ?)", ("Kabir", 5, 20))
conn.commit()
cursor.execute("SELECT name, score FROM students")
print(cursor.fetchall())

cursor.execute("DELETE FROM students WHERE name = ?", ("Kabir",))
conn.commit()
cursor.execute("SELECT name, score FROM students")
print(cursor.fetchall())

conn.close()