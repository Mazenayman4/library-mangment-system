import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from library import Library


def is_borrowed(lib):
    return lib.get_books()[0]["borrowed"]


def test_borrow_available_book():
    lib = Library(":memory:")
    lib.add_book("Clean Code")
    assert lib.borrow_book("Clean Code") is True
    assert is_borrowed(lib) is True


def test_borrow_book_twice_is_rejected():
    lib = Library(":memory:")
    lib.add_book("Clean Code")
    lib.borrow_book("Clean Code")
    assert lib.borrow_book("Clean Code") is False
    assert is_borrowed(lib) is True


def test_return_borrowed_book():
    lib = Library(":memory:")
    lib.add_book("Clean Code")
    lib.borrow_book("Clean Code")
    assert lib.return_book("Clean Code") is True
    assert is_borrowed(lib) is False


def test_return_available_book_is_rejected():
    lib = Library(":memory:")
    lib.add_book("Clean Code")
    assert lib.return_book("Clean Code") is False
    assert is_borrowed(lib) is False


def test_missing_or_empty_title_is_rejected():
    lib = Library(":memory:")
    for title in ["Unknown", "", "   "]:
        assert lib.borrow_book(title) is False
        assert lib.return_book(title) is False


def test_borrow_and_return_ignore_case():
    lib = Library(":memory:")
    lib.add_book("Clean Code")
    assert lib.borrow_book("clean code") is True
    assert lib.return_book("CLEAN CODE") is True


def test_book_can_be_borrowed_again_after_return():
    lib = Library(":memory:")
    lib.add_book("Clean Code")
    lib.borrow_book("Clean Code")
    lib.return_book("Clean Code")
    assert lib.borrow_book("Clean Code") is True


def test_borrowing_changes_only_that_book():
    lib = Library(":memory:")
    lib.add_book("Clean Code")
    lib.add_book("Java")
    lib.borrow_book("Java")
    assert {b["title"]: b["borrowed"] for b in lib.get_books()} == {
        "Clean Code": False,
        "Java": True,
    }


def test_borrowed_status_is_saved_after_restart(tmp_path):
    path = str(tmp_path / "test.db")
    lib = Library(path)
    lib.add_book("Clean Code")
    lib.borrow_book("Clean Code")
    assert is_borrowed(Library(path)) is True
