import csv
import sqlite3
connection = sqlite3.connect("users.db")
cursor = connection.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    age INTEGER
)
""")
cursor.execute("DELETE FROM users")
with open("users.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        cursor.execute(
            "INSERT INTO users (name, email, age) VALUES (?, ?, ?)",
            (row["name"], row["email"], int(row["age"]))
        )
connection.commit()

cursor.execute("SELECT * FROM users")
users = cursor.fetchall()
print("Imported Users:")
for user in users:
    print(user)
connection.close()