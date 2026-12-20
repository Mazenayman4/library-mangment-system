import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from library import Library


def test_same_title_is_rejected():
    lib = Library(":memory:")
    assert lib.add_book("Clean Code") is True
    assert lib.add_book("Clean Code") is False
    assert len(lib.get_books()) == 1


def test_duplicate_check_ignores_case():
    lib = Library(":memory:")
    lib.add_book("Clean Code")
    assert lib.add_book("clean code") is False
    assert lib.add_book("CLEAN CODE") is False
    assert len(lib.get_books()) == 1


def test_duplicate_check_ignores_outer_spaces():
    lib = Library(":memory:")
    lib.add_book("Clean Code")
    assert lib.add_book("  Clean Code  ") is False
    assert len(lib.get_books()) == 1


def test_duplicate_does_not_change_the_first_book():
    lib = Library(":memory:")
    lib.add_book("Clean Code", "Robert Martin", 2008)
    assert lib.add_book("Clean Code", "Someone Else", 2020) is False
    book = lib.get_books()[0]
    assert book["author"] == "Robert Martin"
    assert book["year"] == 2008


def test_different_titles_are_accepted():
    lib = Library(":memory:")
    assert lib.add_book("Clean Code") is True
    assert lib.add_book("Clean Coder") is True
    assert len(lib.get_books()) == 2


def test_book_can_be_added_again_after_delete():
    lib = Library(":memory:")
    lib.add_book("Clean Code")
    lib.delete_book("Clean Code")
    assert lib.add_book("Clean Code") is True


def test_is_duplicate():
    lib = Library(":memory:")
    lib.add_book("Clean Code")
    assert lib.is_duplicate("clean code") is True
    assert lib.is_duplicate("Java") is False
    assert lib.is_duplicate("") is False


def test_duplicate_is_rejected_after_restart(tmp_path):
    path = str(tmp_path / "test.db")
    Library(path).add_book("Clean Code")
    assert Library(path).add_book("Clean Code") is False
