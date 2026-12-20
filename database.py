"""SQLite storage for the Library Management System.

Every book is saved in one table, so books stay after the app restarts.
"""

import sqlite3


class Database:
    def __init__(self, path="library.db"):
        # check_same_thread=False lets the Flask web app use the same connection
        self.conn = sqlite3.connect(path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL DEFAULT '',
                year INTEGER,
                borrowed INTEGER NOT NULL DEFAULT 0
            )
            """
        )
        self.conn.commit()

    @staticmethod
    def _to_dict(row):
        return {
            "title": row["title"],
            "author": row["author"],
            "year": row["year"],
            "borrowed": bool(row["borrowed"]),
        }

    def insert_book(self, title, author="", year=None):
        """Save a new book."""
        self.conn.execute(
            "INSERT INTO books (title, author, year) VALUES (?, ?, ?)",
            (title, author, year),
        )
        self.conn.commit()

    def get_all_books(self):
        """Return all books as dictionaries, sorted A to Z by title."""
        rows = self.conn.execute("SELECT * FROM books ORDER BY LOWER(title)").fetchall()
        return [self._to_dict(row) for row in rows]

    def find_book(self, title):
        """Return the book with this title (ignoring case), or None."""
        row = self.conn.execute(
            "SELECT * FROM books WHERE LOWER(title) = LOWER(?)", (title.strip(),)
        ).fetchone()
        return self._to_dict(row) if row else None

    def delete_book(self, title):
        """Delete the book with this title. Returns True if a book was deleted."""
        cursor = self.conn.execute(
            "DELETE FROM books WHERE LOWER(title) = LOWER(?)", (title.strip(),)
        )
        self.conn.commit()
        return cursor.rowcount > 0

    def set_borrowed(self, title, value):
        """Mark a book as borrowed (True) or available (False). Returns True if found."""
        cursor = self.conn.execute(
            "UPDATE books SET borrowed = ? WHERE LOWER(title) = LOWER(?)",
            (1 if value else 0, title.strip()),
        )
        self.conn.commit()
        return cursor.rowcount > 0
