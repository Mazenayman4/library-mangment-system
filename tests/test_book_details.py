import os
import sys
from datetime import date

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from library import Library


def test_author_and_year_are_saved():
    lib = Library(":memory:")
    assert lib.add_book("Clean Code", "Robert Martin", 2008) is True
    book = lib.get_books()[0]
    assert book["author"] == "Robert Martin"
    assert book["year"] == 2008


def test_year_from_a_form_is_saved_as_a_number():
    # Web forms send everything as text, for example "2008"
    lib = Library(":memory:")
    lib.add_book("Clean Code", "Robert Martin", " 2008 ")
    assert lib.get_books()[0]["year"] == 2008


def test_author_and_year_are_optional():
    lib = Library(":memory:")
    assert lib.add_book("Clean Code") is True
    assert lib.add_book("Java", "", "") is True
    for book in lib.get_books():
        assert book["author"] == ""
        assert book["year"] is None


def test_author_spaces_are_removed():
    lib = Library(":memory:")
    lib.add_book("Clean Code", "  Robert Martin  ")
    assert lib.get_books()[0]["author"] == "Robert Martin"


def test_year_that_is_not_a_number_is_rejected():
    lib = Library(":memory:")
    assert lib.add_book("Clean Code", "Robert Martin", "abc") is False
    assert lib.get_books() == []


def test_zero_and_negative_years_are_rejected():
    lib = Library(":memory:")
    assert lib.add_book("Book A", "", 0) is False
    assert lib.add_book("Book B", "", -5) is False
    assert lib.get_books() == []


def test_future_year_is_rejected():
    lib = Library(":memory:")
    next_year = date.today().year + 1
    assert lib.add_book("Clean Code", "Robert Martin", next_year) is False
    assert lib.get_books() == []


def test_this_year_is_accepted():
    lib = Library(":memory:")
    this_year = date.today().year
    assert lib.add_book("New Book", "", this_year) is True
