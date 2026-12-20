import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from database import Database
from library import Library


def test_books_are_saved_after_restart(tmp_path):
    path = str(tmp_path / "test.db")
    Library(path).add_book("Clean Code")
    reopened = Library(path)
    assert [book["title"] for book in reopened.get_books()] == ["Clean Code"]


def test_delete_is_saved_after_restart(tmp_path):
    path = str(tmp_path / "test.db")
    lib = Library(path)
    lib.add_book("Clean Code")
    lib.delete_book("Clean Code")
    assert Library(path).get_books() == []


def test_find_book_ignores_case():
    db = Database(":memory:")
    db.insert_book("Clean Code")
    assert db.find_book("clean code")["title"] == "Clean Code"
    assert db.find_book("Unknown") is None


def test_set_borrowed():
    db = Database(":memory:")
    db.insert_book("Clean Code")
    assert db.set_borrowed("Clean Code", True) is True
    assert db.find_book("Clean Code")["borrowed"] is True
    assert db.set_borrowed("Unknown", True) is False


def test_new_book_is_available():
    db = Database(":memory:")
    db.insert_book("Clean Code")
    assert db.get_all_books()[0]["borrowed"] is False
