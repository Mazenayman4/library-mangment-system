import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from library import Library

STUDENT_ID = "231234"


def is_borrowed(lib):
    return lib.get_books()[0]["borrowed"]


def test_borrow_available_book():
    lib = Library(":memory:")
    lib.add_book("Clean Code")
    assert lib.borrow_book("Clean Code", STUDENT_ID) is True
    assert is_borrowed(lib) is True


def test_borrow_book_twice_is_rejected():
    lib = Library(":memory:")
    lib.add_book("Clean Code")
    lib.borrow_book("Clean Code", STUDENT_ID)
    assert lib.borrow_book("Clean Code", STUDENT_ID) is False
    assert is_borrowed(lib) is True


def test_return_borrowed_book():
    lib = Library(":memory:")
    lib.add_book("Clean Code")
    lib.borrow_book("Clean Code", STUDENT_ID)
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
        assert lib.borrow_book(title, STUDENT_ID) is False
        assert lib.return_book(title) is False


def test_borrow_and_return_ignore_case():
    lib = Library(":memory:")
    lib.add_book("Clean Code")
    assert lib.borrow_book("clean code", STUDENT_ID) is True
    assert lib.return_book("CLEAN CODE") is True


def test_book_can_be_borrowed_again_after_return():
    lib = Library(":memory:")
    lib.add_book("Clean Code")
    lib.borrow_book("Clean Code", STUDENT_ID)
    lib.return_book("Clean Code")
    assert lib.borrow_book("Clean Code", STUDENT_ID) is True


def test_borrowing_changes_only_that_book():
    lib = Library(":memory:")
    lib.add_book("Clean Code")
    lib.add_book("Java")
    lib.borrow_book("Java", STUDENT_ID)
    assert {b["title"]: b["borrowed"] for b in lib.get_books()} == {
        "Clean Code": False,
        "Java": True,
    }


def test_borrowed_status_is_saved_after_restart(tmp_path):
    path = str(tmp_path / "test.db")
    lib = Library(path)
    lib.add_book("Clean Code")
    lib.borrow_book("Clean Code", STUDENT_ID)
    assert is_borrowed(Library(path)) is True


def test_borrowing_saves_the_student_id():
    lib = Library(":memory:")
    lib.add_book("Clean Code")
    assert lib.borrow_book("Clean Code", " 231234 ") is True
    assert lib.get_books()[0]["borrowed_by"] == "231234"


def test_borrow_without_student_id_is_rejected():
    lib = Library(":memory:")
    lib.add_book("Clean Code")
    for student_id in ["", "   ", None]:
        assert lib.borrow_book("Clean Code", student_id) is False
    assert is_borrowed(lib) is False


def test_second_student_does_not_replace_the_first():
    lib = Library(":memory:")
    lib.add_book("Clean Code")
    lib.borrow_book("Clean Code", "231234")
    assert lib.borrow_book("Clean Code", "239999") is False
    assert lib.get_books()[0]["borrowed_by"] == "231234"


def test_returning_clears_the_student_id():
    lib = Library(":memory:")
    lib.add_book("Clean Code")
    lib.borrow_book("Clean Code", "231234")
    lib.return_book("Clean Code")
    assert lib.get_books()[0]["borrowed_by"] == ""
