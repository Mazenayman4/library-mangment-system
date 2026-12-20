"""Tests for the web pages, using Flask's test client."""
import os
import sys
import uuid

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app  # noqa: E402


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    added = []
    with app.test_client() as client:
        client.added = added
        yield client
    # Clean up any test books so the real database stays tidy.
    for title in added:
        app.library.delete_book(title)


def unique_title():
    return f"Test Book {uuid.uuid4().hex[:8]}"


def add(client, title, author="Test Author", year="2020"):
    client.added.append(title)
    return client.post("/add", data={"title": title, "author": author, "year": year},
                       follow_redirects=True)


def test_home_page_opens(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Library Management System" in response.data


def test_add_book_appears_on_home_page(client):
    title = unique_title()
    response = add(client, title)
    assert response.status_code == 200
    assert title.encode() in response.data
    assert b"Book added" in response.data


def test_delete_book_removes_it_from_page(client):
    title = unique_title()
    add(client, title)
    response = client.post("/delete", data={"title": title}, follow_redirects=True)
    assert response.status_code == 200
    assert b"Book deleted" in response.data
    assert f"<td>{title}</td>".encode() not in response.data


def test_add_with_empty_title_shows_error(client):
    response = client.post("/add", data={"title": "", "author": "", "year": ""},
                           follow_redirects=True)
    assert b"Please enter a title" in response.data


def test_search_found_and_not_found(client):
    title = unique_title()
    add(client, title)
    found = client.get("/search", query_string={"title": title}, follow_redirects=True)
    assert b"Found" in found.data
    missing = client.get("/search", query_string={"title": unique_title()},
                         follow_redirects=True)
    assert b"Book not found" in missing.data


class FakeLibrary:
    """Small stand-in for Library, so these tests check only the web pages.

    Saving author/year and borrowing are other team members' features; the
    page must show them correctly whatever library.py returns.
    """

    def __init__(self):
        self.books = []

    def add_book(self, title, author="", year=None):
        self.books.append({"title": title, "author": author, "year": year,
                           "borrowed": False, "borrowed_by": ""})
        return True

    def get_books(self):
        return [dict(b) for b in self.books]

    def _find(self, title):
        return next((b for b in self.books if b["title"] == title), None)

    def borrow_book(self, title, borrower_id):
        book = self._find(title)
        if not book or book["borrowed"] or not borrower_id:
            return False
        book["borrowed"] = True
        book["borrowed_by"] = borrower_id
        return True

    def return_book(self, title):
        book = self._find(title)
        if not book or not book["borrowed"]:
            return False
        book["borrowed"] = False
        book["borrowed_by"] = ""
        return True


@pytest.fixture
def fake_client():
    app = create_app(FakeLibrary())
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_table_shows_author_year_and_status(fake_client):
    response = fake_client.post("/add", data={"title": "Clean Code", "author": "Robert Martin",
                                              "year": "2008"}, follow_redirects=True)
    assert b"Robert Martin" in response.data
    assert b"2008" in response.data
    assert b"Available" in response.data


def test_borrow_and_return(fake_client):
    fake_client.post("/add", data={"title": "Clean Code"})
    borrowed = fake_client.post("/borrow", data={"title": "Clean Code", "borrower_id": "231234"},
                                follow_redirects=True)
    assert b"Book borrowed" in borrowed.data
    assert b"<td>231234</td>" in borrowed.data
    assert b">Return<" in borrowed.data
    returned = fake_client.post("/return", data={"title": "Clean Code"}, follow_redirects=True)
    assert b"Book returned" in returned.data
    assert b"Available" in returned.data
    assert b"<td>231234</td>" not in returned.data


def test_stats_show_total_available_and_borrowed(fake_client):
    for title in ["Algorithms", "Clean Code", "Design Patterns"]:
        fake_client.post("/add", data={"title": title})
    fake_client.post("/borrow", data={"title": "Design Patterns", "borrower_id": "231234"})
    page = fake_client.get("/").data.decode()
    assert 'Total books</span>\n        <span class="stat-value">3<' in page
    assert 'stat-value available">2<' in page
    assert 'stat-value borrowed">1<' in page


def test_year_outside_range_shows_error(fake_client):
    response = fake_client.post("/add", data={"title": "Future Book", "year": "3000"},
                                follow_redirects=True)
    assert b"Year must be a number between 1 and" in response.data
    assert b"Future Book</td>" not in response.data


def test_borrow_without_student_id_shows_error(fake_client):
    fake_client.post("/add", data={"title": "Clean Code"})
    response = fake_client.post("/borrow", data={"title": "Clean Code", "borrower_id": "  "},
                                follow_redirects=True)
    assert b"Please enter the student ID" in response.data
    assert b"Book borrowed" not in response.data
    assert b">Return<" not in response.data
