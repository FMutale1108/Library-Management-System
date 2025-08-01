import sqlite3

print("Connecting to database...")

# Connect to the existing library.db
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# Create the borrowed_books table
cursor.execute("""
CREATE TABLE IF NOT EXISTS borrowed_books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    book_id INTEGER NOT NULL,
    user_name TEXT NOT NULL,
    date_borrowed TEXT NOT NULL,
    due_date TEXT NOT NULL,
    FOREIGN KEY (book_id) REFERENCES books(id)
);
""")

conn.commit()
conn.close()

print("borrowed_books table created successfully.")