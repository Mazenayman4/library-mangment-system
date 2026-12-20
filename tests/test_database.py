import os
import sqlite3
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

def test_new_book_has_no_borrower():
    db = Database(":memory:")
    db.insert_book("Clean Code")
    assert db.find_book("Clean Code")["borrowed_by"] == ""


def test_borrower_id_is_saved():
    db = Database(":memory:")
    db.insert_book("Clean Code")
    db.set_borrowed("Clean Code", True, " 231234 ")
    book = db.find_book("Clean Code")
    assert book["borrowed"] is True
    assert book["borrowed_by"] == "231234"


def test_return_clears_borrower_id():
    db = Database(":memory:")
    db.insert_book("Clean Code")
    db.set_borrowed("Clean Code", True, "231234")
    db.set_borrowed("Clean Code", False)
    book = db.find_book("Clean Code")
    assert book["borrowed"] is False
    assert book["borrowed_by"] == ""


def test_borrower_id_is_saved_after_restart(tmp_path):
    path = str(tmp_path / "library.db")
    db = Database(path)
    db.insert_book("Clean Code")
    db.set_borrowed("Clean Code", True, "231234")
    db.conn.close()
    assert Database(path).find_book("Clean Code")["borrowed_by"] == "231234"


def test_old_database_gets_the_new_column(tmp_path):
    # A database made before this feature, like the one on the live site
    path = str(tmp_path / "old.db")
    old = sqlite3.connect(path)
    old.execute(
        "CREATE TABLE books (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, "
        "author TEXT NOT NULL DEFAULT '', year INTEGER, borrowed INTEGER NOT NULL DEFAULT 0)"
    )
    old.execute("INSERT INTO books (title, author, year, borrowed) VALUES ('Calculus', 'James Stewart', 1987, 1)")
    old.commit()
    old.close()

    book = Database(path).find_book("Calculus")
    assert book["author"] == "James Stewart"
    assert book["borrowed"] is True
    assert book["borrowed_by"] == ""
