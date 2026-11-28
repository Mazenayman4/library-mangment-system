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

    def _find(self, name):
        """Return the stored book that matches name (ignoring case), or None."""
        if not name:
            return None
        target = name.strip().lower()
        for book in self.books:
            if book.lower() == target:
                return book
        return None

    def search_book(self, name):
        """Return True if the book exists (case-insensitive)."""
        return self._find(name) is not None

    def delete_book(self, name):
        """Delete a book (case-insensitive). Returns False if not found."""
        book = self._find(name)
        if book is None:
            return False
        self.books.remove(book)
        return True