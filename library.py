"""Core logic for the Library Management System.

Books are stored in a SQLite database (see database.py), so they stay
after the app restarts.
"""

from datetime import date

from database import Database


class Library:
    def __init__(self, db_path="library.db"):
        # Use db_path=":memory:" for a fresh, temporary library (used in tests).
        self.db = Database(db_path)

    def add_book(self, title, author="", year=None):
        """Add a book with an optional author and year.

        Returns False if the title is empty, the book already exists,
        or the year is not valid.
        """
        if not title or not title.strip():
            return False
        if self.is_duplicate(title):
            return False
        # The year is optional. If it is given, it must be a valid year.
        year = str(year).strip() if year is not None else ""
        if year and not self.is_valid_year(year):
            return False
        author = (author or "").strip()
        self.db.insert_book(title.strip(), author, int(year) if year else None)
        return True

    @staticmethod
    def is_valid_year(year):
        """Return True if the year is a whole number between 1 and this year."""
        text = str(year).strip()
        if not text.isdigit():
            return False
        return 1 <= int(text) <= date.today().year

    def get_books(self):
        """Return all books, sorted A to Z by title."""
        return self.db.get_all_books()

    def _find(self, title):
        """Return the stored book that matches the title (ignoring case), or None."""
        if not title or not title.strip():
            return None
        return self.db.find_book(title)

    def search_book(self, title):
        """Return True if the book exists (case-insensitive)."""
        return self._find(title) is not None

    def delete_book(self, title):
        """Delete a book. Returns False if not found."""
        if self._find(title) is None:
            return False
        return self.db.delete_book(title)

    def is_duplicate(self, title):
        """Return True if a book with this title already exists (ignoring case)."""
        return self._find(title) is not None

    def borrow_book(self, title, borrower_id):
        """Mark a book as borrowed by the student with this ID.

        Returns False if the ID is empty, or the book is not found
        or already borrowed.
        """
        borrower_id = str(borrower_id or "").strip()
        if not borrower_id:
            return False
        book = self._find(title)
        if book is None or book["borrowed"]:
            return False
        return self.db.set_borrowed(title, True, borrower_id)

    def return_book(self, title):
        """Mark a book as available and clear the student ID.

        Returns False if the book is not found or not borrowed.
        """
        book = self._find(title)
        if book is None or not book["borrowed"]:
            return False
        return self.db.set_borrowed(title, False)
