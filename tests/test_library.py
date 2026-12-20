import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from library import Library


def titles(lib):
    return [book["title"] for book in lib.get_books()]


def test_add_book():
    lib = Library(":memory:")
    assert lib.add_book("Clean Code") is True
    assert titles(lib) == ["Clean Code"]


def test_add_empty_book_is_rejected():
    lib = Library(":memory:")
    assert lib.add_book("") is False
    assert lib.add_book("   ") is False
    assert lib.get_books() == []


def test_add_book_strips_spaces():
    lib = Library(":memory:")
    lib.add_book("  Python Basics  ")
    assert titles(lib) == ["Python Basics"]


def test_book_format():
    lib = Library(":memory:")
    lib.add_book("Clean Code")
    book = lib.get_books()[0]
    assert set(book) == {"title", "author", "year", "borrowed", "borrowed_by"}
    assert book["borrowed"] is False


def test_books_are_sorted():
    lib = Library(":memory:")
    lib.add_book("Java")
    lib.add_book("algorithms")
    lib.add_book("Clean Code")
    assert titles(lib) == ["algorithms", "Clean Code", "Java"]


def test_view_books_when_empty():
    assert Library(":memory:").get_books() == []


def test_search_existing_book():
    lib = Library(":memory:")
    lib.add_book("Clean Code")
    assert lib.search_book("Clean Code") is True


def test_search_missing_book():
    assert Library(":memory:").search_book("Unknown") is False


def test_search_is_case_insensitive():
    lib = Library(":memory:")
    lib.add_book("Clean Code")
    assert lib.search_book("clean code") is True
    assert lib.search_book("CLEAN CODE") is True


def test_delete_existing_book():
    lib = Library(":memory:")
    lib.add_book("Clean Code")
    assert lib.delete_book("Clean Code") is True
    assert lib.get_books() == []


def test_delete_missing_book():
    assert Library(":memory:").delete_book("Unknown") is False


def test_delete_is_case_insensitive():
    lib = Library(":memory:")
    lib.add_book("Clean Code")
    assert lib.delete_book("clean code") is True
    assert lib.get_books() == []
