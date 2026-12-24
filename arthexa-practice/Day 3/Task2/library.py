import sqlite3


# Connect to SQLite database

db = sqlite3.connect("library.db")

db.execute("PRAGMA foreign_keys = ON")


# Create tables

db.executescript("""

CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY,
    title TEXT,
    author TEXT,
    year INTEGER
);

CREATE TABLE IF NOT EXISTS members (
    id INTEGER PRIMARY KEY,
    name TEXT
);

CREATE TABLE IF NOT EXISTS loans (
    book_id INTEGER PRIMARY KEY REFERENCES books(id),
    member_id INTEGER NOT NULL REFERENCES members(id)
);

""")


# Book records

books = [
    (1, "The Guide", "R. K. Narayan", 1958),
    (2, "Swami and Friends", "R. K. Narayan", 1935),
    (3, "Five Point Someone", "Chetan Bhagat", 2004),
    (4, "2 States", "Chetan Bhagat", 2009),
    (5, "Wings of Fire",
     "A. P. J. Abdul Kalam and Arun Tiwari", 1999)
]


# Member records

members = [
    (1, "Saket"),
    (2, "Asha"),
    (3, "Ravi")
]


# Loan records

loans = [
    (1, 2),
    (3, 1)
]


# Insert books

db.executemany(
    "INSERT OR IGNORE INTO books VALUES (?, ?, ?, ?)",
    books
)


# Insert members

db.executemany(
    "INSERT OR IGNORE INTO members VALUES (?, ?)",
    members
)


# Insert loans

db.executemany(
    "INSERT OR IGNORE INTO loans VALUES (?, ?)",
    loans
)


# Save changes

db.commit()


# Read SQL queries from queries.sql

with open("queries.sql", encoding="utf-8") as file:

    queries = file.read().strip().split("\n\n")


# Execute SQL queries

for number, query in enumerate(queries, 1):

    print(f"\nQuery {number}")

    for row in db.execute(query):

        print(*row, sep=" | ")


# Close database connection

db.close()