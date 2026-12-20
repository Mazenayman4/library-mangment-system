# Milestones

The project was built in two milestones on GitHub. Every feature was built on its own branch
and merged into `main` through a pull request reviewed by a teammate.

## Phase 1: Desktop app (November 2026)
Goal: a working desktop app with tests and CI.

| Work | Owner | Pull request |
|---|---|---|
| Tkinter GUI | Ali | #1, #2 |
| Library class with add, view, search and delete | Mazen | #4 |
| Unit tests with pytest and GitHub Actions CI | Mazen | #4 |
| README | Mazen | #8 |
| Case-insensitive search and delete | Mazen | #10 |
| Connect the GUI to the Library class | Mazen | #12 |

Result: desktop app with 10 passing tests and CI on every pull request.

## Phase 2: Full features (December 2026)
Goal: a web app with a database, more features, full documentation and live deployment.

| Work | Owner | Pull request |
|---|---|---|
| SRS, class and architecture diagrams | Abdelrahman | #20 |
| Shared Library contract (book format and function names) | Mazen | #21 |
| Flask web interface: add, delete and search | Ali | #18 |
| Books table with author, year, status and Borrow/Return buttons | Ali | #19 |
| Use case, sequence and activity diagrams | Ali | #19 |
| SQLite database (books saved after restart) | Mazen | #22 |
| Save author and year with validation | Mazen | #24 |
| Page redesign: counters, filters, footer | Ali | #26 |
| Prevent duplicate books | Abdelrahman | #27 |
| Borrow and return | Abdelrahman | #28 |
| Update SRS and diagrams to match the database | Abdelrahman | #29 |
| Live deployment on PythonAnywhere and automatic deployment (CD) | Mazen | #31 |
| Save the borrower ID (database part) | Mazen | #32 |
| Ask for the student ID when borrowing and show Borrowed by | Ali | #35 |

Result: live web app at https://nulibrary.pythonanywhere.com with 56 passing tests,
CI on every pull request and automatic deployment after every merge.
