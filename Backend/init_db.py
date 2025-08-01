# backend/init_db.py

import sqlite3

# Connect to (or create) the database file
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# Create a books table
cursor.execute('''
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    image_url TEXT,
    is_borrowed INTEGER DEFAULT 0
)
''')

# Optional: Add sample books (you can add more if you want)
sample_books = [
    ("Atomic Habits", "James Clear", "https://covers.openlibrary.org/b/id/10958361-L.jpg"),
    ("The Power of Now", "Eckhart Tolle", "https://covers.openlibrary.org/b/id/10565016-L.jpg"),
    ("Sapiens", "Yuval Noah Harari", "https://covers.openlibrary.org/b/id/10650461-L.jpg")
]

cursor.executemany("INSERT INTO books (title, author, image_url) VALUES (?, ?, ?)", sample_books)

# Save and close
conn.commit()
conn.close()

print("Database created and sample data inserted.")