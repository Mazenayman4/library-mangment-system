# Software Requirements Specification (SRS)

**Project:** Library Management System, Phase 2
**Team:** Mazen Ayman, Abdelrahman, Ali Hamed

## 1. Introduction

### 1.1 Purpose

This document describes what the Phase 2 Library Management System must do. The team uses it to build and test the app, and to check that the finished app is complete.

### 1.2 Scope

In Phase 1 the system was a Tkinter desktop app that kept books in memory. In Phase 2 it becomes a website built with Flask and HTML. Books are saved in a SQLite database, and the site is deployed online so anyone can open it from a link.

Not included in Phase 2: user accounts and login, borrower names, due dates, fines, and more than one copy of the same book.

### 1.3 Definitions

| Term | Meaning |
|---|---|
| Book | A record with a title, author, year, borrowed status and the ID of the student who borrowed it |
| Student ID | The ID entered when a book is borrowed, for example 231234 |
| Duplicate | A book whose title matches an existing one, ignoring upper and lower case and spaces at the start or end |
| Available | The book is not borrowed |
| Borrowed | The book is borrowed and not yet returned |
| Route | A web address in the Flask app, for example `/add` |

## 2. Overall description

### 2.1 Users

There is one type of user: a visitor who opens the website. Every visitor can use every feature, and no login is needed.

### 2.2 Environment

- **Server:** Python 3.10 or newer, with Flask
- **Database:** SQLite
- **Client:** any modern web browser
- **Testing:** pytest, run by GitHub Actions on every pull request to `main`

### 2.3 Constraints

- The web layer (`app.py`) uses only the public functions of the `Library` class and does not access the database directly. Only the `Database` class (`database.py`) runs SQL.
- Function names and the book format follow the team's shared contract (section 5).

### 2.4 Assumption

- A title identifies one book, so two books with the same title but different authors cannot both be added.

## 3. Functional requirements

| ID | Requirement | Function | Route |
|---|---|---|---|
| FR-1 | The user can add a book with a title, author and year. Title is required; author and year are optional. | `add_book` | `POST /add` |
| FR-2 | The system rejects a book whose title is empty or only spaces. | `add_book` | `POST /add` |
| FR-3 | The system rejects a duplicate book and leaves the existing book unchanged. | `add_book` | `POST /add` |
| FR-4 | The user can see all books in a table with title, author, year, status and who borrowed it, sorted A to Z by title. | `get_books` | `GET /` |
| FR-5 | The user can search by title, ignoring upper and lower case, and is told whether the book exists. | `search_book` | `GET /search` |
| FR-6 | The user can delete a book. If it does not exist, the system says so. | `delete_book` | `POST /delete` |
| FR-7 | The user can borrow an available book by entering a student ID. Its status becomes Borrowed and the ID is saved. | `borrow_book` | `POST /borrow` |
| FR-8 | The system refuses to borrow a book that is not found or already borrowed, or if the student ID is empty. | `borrow_book` | `POST /borrow` |
| FR-9 | The user can return a borrowed book. Its status becomes Available and the student ID is cleared. | `return_book` | `POST /return` |
| FR-10 | The system refuses to return a book that is not found or not borrowed. | `return_book` | `POST /return` |
| FR-11 | The system shows a message after each action saying whether it worked. | – | all except `GET /` |
| FR-12 | Books, their borrowed status and the student IDs are still there after the app restarts. | all | – |
| FR-13 | If a year is given, it must be a whole number between 1 and the current year. Otherwise the book is rejected. | `add_book` | `POST /add` |
| FR-14 | The user can filter the table to show all books, only available books or only borrowed books. | `get_books` | `GET /` |
| FR-15 | The home page shows how many books there are in total, how many are available and how many are borrowed. | `get_books` | `GET /` |

## 4. Non-functional requirements

| ID | Type | Requirement |
|---|---|---|
| NFR-1 | Usability | All features are reachable from the home page. |
| NFR-2 | Reliability | Invalid input, such as an empty title or a year that is not a number, shows a message and does not crash the app. |
| NFR-3 | Maintainability | The web pages, the logic and the database are separate parts, so one can change without rewriting the others. |
| NFR-4 | Testability | The logic can be tested without opening a browser. |
| NFR-5 | Quality | All automated tests must pass before a pull request is merged into `main`. |
| NFR-6 | Security | User input is passed to SQL as parameters and never joined into the query text. |
| NFR-7 | Availability | The app is deployed online and opens from a public link. After every merge to `main`, GitHub Actions runs the tests and, only if they pass, deploys the new version automatically. |
| NFR-8 | Security | The `/deploy` route only works with a secret key (`DEPLOY_SECRET`) kept in GitHub Secrets and on the server, never in the code. |

## 5. Interfaces

### 5.1 Functions of the `Library` class

| Function | Returns |
|---|---|
| `add_book(title, author, year)` | `True` if added; `False` if the title is empty, the book already exists, or the year is not valid |
| `get_books()` | List of book dictionaries, sorted A to Z |
| `search_book(title)` | `True` or `False`, ignoring upper and lower case |
| `delete_book(title)` | `True` if deleted; `False` if not found |
| `borrow_book(title, borrower_id)` | `True` if borrowed; `False` if the student ID is empty, or the book is not found or already borrowed |
| `return_book(title)` | `True` if returned; `False` if not found or not borrowed |

### 5.2 Data: one book

```python
{"title": "Clean Code", "author": "Robert Martin", "year": 2008, "borrowed": True, "borrowed_by": "231234"}
```

| Field | Type | Rules |
|---|---|---|
| `title` | text | Required, unique ignoring upper and lower case |
| `author` | text | Can be an empty string |
| `year` | whole number | Can be `None`; otherwise between 1 and the current year |
| `borrowed` | true or false | `False` for a new book |
| `borrowed_by` | text | The student ID; an empty string when the book is available |

## 6. Acceptance tests

| Test | Steps | Expected result | Covers |
|---|---|---|---|
| AT-1 | Add "Clean Code", Robert Martin, 2008 | Book appears in the table as Available | FR-1, FR-4, FR-11 |
| AT-2 | Add a book with an empty title | Rejected, table unchanged | FR-2 |
| AT-3 | Add "Clean Code", then add "clean code" | Second one rejected, only one book in the table | FR-3 |
| AT-4 | Search for "CLEAN CODE" | Book is found | FR-5 |
| AT-5 | Borrow "Clean Code" with student ID 231234 | Status becomes Borrowed and the table shows 231234 | FR-7 |
| AT-6 | Call `borrow_book` again on the borrowed book | Returns `False` | FR-8 |
| AT-7 | Return "Clean Code" | Status becomes Available and the student ID is cleared | FR-9 |
| AT-8 | Call `return_book` on the available book | Returns `False` | FR-10 |
| AT-9 | Delete "Clean Code" | Book is removed from the table | FR-6 |
| AT-10 | Add and borrow a book, then restart the app | Book is still there and still Borrowed | FR-12 |
| AT-11 | Add a book with the year 3000 | Rejected with a message, table unchanged | FR-13 |
| AT-12 | Call `borrow_book` with an empty student ID | Returns `False`, book stays Available | FR-8 |

## 7. Diagrams

- [Class diagram](diagrams/class_diagram.svg)
- [Architecture diagram](diagrams/architecture_diagram.svg)
- [Use case diagram](diagrams/use_case_diagram.svg)
- [Sequence diagram: add a book](diagrams/sequence_diagram_add_book.svg)
- [Activity diagram: add a book](diagrams/activity_diagram_add_book.svg)
