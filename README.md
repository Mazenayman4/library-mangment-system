# Library Management System

A web app to manage the books of a small library: add, search, borrow, return and delete books.
Built with Python and Flask, with a SQLite database, automatic tests and automatic deployment.

**Live site:** https://nulibrary.pythonanywhere.com

Software Engineering team project, Nile University.

## Features
- Add a book with its title, author and year
- See all books in a table, sorted A to Z
- Search books by title (not case-sensitive)
- Filter books by status: all, available or borrowed
- Borrow a book and return it
- Delete a book
- No duplicate books (the same title cannot be added twice)
- The year must be a number between 1 and the current year
- Counters for total, available and borrowed books
- Books are saved in a database, so they stay after the app restarts

## Tech stack
| Part | Tool |
|---|---|
| Language | Python 3.11+ |
| Web framework | Flask |
| Database | SQLite |
| Tests | pytest |
| CI/CD | GitHub Actions |
| Hosting | PythonAnywhere |

## Run it on your computer
1. Clone the project:
   ```
   git clone https://github.com/Mazenayman4/library-mangment-system.git
   cd library-mangment-system
   ```
2. Install the requirements:
   ```
   python -m pip install -r requirements.txt
   ```
3. Start the app:
   ```
   python app.py
   ```
4. Open http://127.0.0.1:5000 in your browser.

The database file `library.db` is created the first time the app runs.

## Run the tests
```
python -m pytest -v
```

## CI/CD
The workflow is in `.github/workflows/ci.yml`.

- **CI:** on every pull request and every push to `main`, GitHub Actions checks that the code compiles and runs all the tests.
- **CD:** after a merge to `main`, and only if all tests pass, the `deploy` job tells the live site to update itself.
  The site pulls the latest code and reloads. The `/deploy` route only works with a secret key (`DEPLOY_SECRET`),
  which is stored in GitHub Secrets and on the server, never in the code.

## Project structure
| File | Description |
|---|---|
| `app.py` | Flask web app: pages and routes |
| `templates/`, `static/` | HTML page and styles |
| `library.py` | Library logic: add, search, delete, borrow, return, duplicates |
| `database.py` | SQLite storage |
| `deploy.py` | Secure route for automatic deployment |
| `library_GUI.py` | Phase 1 desktop version (Tkinter) |
| `tests/` | Unit and web tests (pytest) |
| `docs/` | SRS, UML diagrams, milestones and Scrum notes |

## Documentation
- [Software Requirements Specification (SRS)](docs/SRS.md)
- UML diagrams in [docs/diagrams](docs/diagrams): use case, sequence, activity, class and architecture
- [Milestones](docs/milestones.md)
- [Scrum notes](docs/scrum-notes.md)

## Team
| Member | GitHub | Main work |
|---|---|---|
| Mazen Ayman | [Mazenayman4](https://github.com/Mazenayman4) | Library logic and shared contract, SQLite database, author and year validation, CI/CD and deployment |
| Ali Hamed | [Alihamed360](https://github.com/Alihamed360) | Flask web interface, books table, page design, use case, sequence and activity diagrams |
| Abdelrahman | [abdelrhmany619-hub](https://github.com/abdelrhmany619-hub) | Prevent duplicates, borrow and return, SRS, class and architecture diagrams |
