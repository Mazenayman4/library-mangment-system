 #Library Management System

A simple desktop app to manage books, built with Python and Tkinter.

  Features
- Add a book
- View all books
- Search for a book
- Delete a book

#Requirements
- Python 3.10 or newer
- Tkinter (included with Python on Windows)

#Run the app
```
python library_GUI.py
```

#Run the tests
```
pip install -r requirements.txt
python -m pytest -v
```

#Project structure
| File | Description |
|---|---|
| `library_GUI.py` | Tkinter user interface |
| `library.py` | Library logic (add, view, search, delete) |
| `tests/test_library.py` | Unit tests with pytest |
| `.github/workflows/ci.yml` | GitHub Actions: runs tests on every push and PR |

#Team
- Mazen Ayman – Logic, tests, CI
- Ali Hamed – GUI
- Abdelrahman – Testing and code review