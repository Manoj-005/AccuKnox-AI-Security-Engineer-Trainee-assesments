import requests
import sqlite3

url = "https://openlibrary.org/search.json?q=python"
response = requests.get(url, timeout=15)
response.raise_for_status()
data = response.json()
print("API data fetched successfully!")
connection = sqlite3.connect("books.db")
cursor = connection.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT,
    publication_year INTEGER
)
""")

books = data.get("docs", [])
for book in books[:10]:

    title = book.get("title")
    authors = book.get("author_name", [])
    author = ", ".join(authors) if authors else "Unknown"
    year = book.get("first_publish_year")

    if not title:
        continue
    cursor.execute("""
        INSERT INTO books
        (title, author, publication_year)
        VALUES (?, ?, ?)
    """, (title, author, year))
connection.commit()
print("Books inserted into database!")
cursor.execute("SELECT * FROM books")
records = cursor.fetchall()
print("\nBOOK DETAILS")
for record in records:
    print(record)
connection.close()