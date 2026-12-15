import sqlite3

conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    grade INTEGER
)
""")

cursor.execute("""
CREATE TABLE results (
    id INTEGER PRIMARY KEY,
    student_id INTEGER,
    quiz TEXT,
    score INTEGER
)
""")

students = [("Asha", 5), ("Ravi", 5), ("Meera", 6)]
for student in students:
    cursor.execute("INSERT INTO students (name, grade) VALUES (?, ?)", student)

results = [(1, "Science", 60), (2, "Science", 35), (1, "Maths", 90), (3, "Science", 80)]
for result in results:
    cursor.execute("INSERT INTO results (student_id, quiz, score) VALUES (?, ?, ?)", result)

conn.commit()