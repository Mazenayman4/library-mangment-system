"""Core logic for the Library Management System.

This file is the shared contract for Phase 2. Every function name below is
agreed by the team. Some functions are still TODO and will be finished in
their own feature branch.
"""


class Library:
    def __init__(self):
        # Each book is a dictionary:
        # {"title": str, "author": str, "year": int or None, "borrowed": bool}
        self.books = []

    def add_book(self, title, author="", year=None):
        """Add a book. Returns False if the title is empty or the book already exists."""
        if not title or not title.strip():
            return False
        if self.is_duplicate(title):
            return False
        # TODO (Mazen, author and year feature): save author and year too.
        self.books.append({"title": title.strip(), "author": "", "year": None, "borrowed": False})
        return True

    def get_books(self):
        """Return copies of all books, sorted A to Z by title."""
        return sorted((dict(book) for book in self.books), key=lambda book: book["title"].lower())

    def _find(self, title):
        """Return the stored book that matches the title (ignoring case), or None."""
        if not title:
            return None
        target = title.strip().lower()
        for book in self.books:
            if book["title"].lower() == target:
                return book
        return None

    def search_book(self, title):
        """Return True if the book exists (case-insensitive)."""
        return self._find(title) is not None

    def delete_book(self, title):
        """Delete a book. Returns False if not found."""
        book = self._find(title)
        if book is None:
            return False
        self.books.remove(book)
        return True

    def is_duplicate(self, title):
        """Return True if a book with this title already exists."""
        # TODO (Abdelrahman, prevent duplicates feature)
        return False

    def borrow_book(self, title):
        """Mark a book as borrowed. Returns False if not found or already borrowed."""
        # TODO (Abdelrahman, borrow and return feature)
        return False

    def return_book(self, title):
        """Mark a book as available. Returns False if not found or not borrowed."""
        # TODO (Abdelrahman, borrow and return feature)
        return False
