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
    assert f"<span>{title}</span>".encode() not in response.data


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
