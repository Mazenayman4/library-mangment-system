"""Core logic for the Library Management System.

This module has no GUI code, so it can be tested automatically (pytest + GitHub Actions).
"""


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, name):
        """Add a book. Returns True if added, False if the name is empty."""
        if not name or not name.strip():
            return False
        self.books.append(name.strip())
        return True

    def get_books(self):
        """Return a copy of all books."""
        return list(self.books)

    def search_book(self, name):
        """Return True if the book exists."""
        if not name:
            return False
        return name.strip() in self.books

    def delete_book(self, name):
        """Delete a book. Returns True if deleted, False if not found."""
        if self.search_book(name):
            self.books.remove(name.strip())
            return True
        return False
