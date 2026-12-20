# Scrum notes

Short notes from our team meetings. Each meeting: what we finished, what we will do next, and what is blocking us.

Team: Mazen Ayman, Ali Hamed, Abdelrahman

---

## Meeting 1: Phase 2 planning
Date: 18 December 2026  
Written by: Mazen Ayman  
Attended: Mazen, Ali, Abdelrahman

Done since last meeting:
- Phase 1 finished: Tkinter desktop app, Library class, 10 unit tests and CI on every pull request
- Feedback from the TA: Phase 2 must be a web app with HTML, so we chose Flask

Decisions:
- Mazen writes a shared contract first (book format and function names), so all three can work at the same time
- Every feature goes on its own branch and is merged through a pull request reviewed by a teammate

Plan until next meeting:
- Mazen: shared Library contract, SQLite database, author and year validation, live deployment and CI/CD
- Ali: Flask web pages (add, delete, search), books table, page design, use case, sequence and activity diagrams
- Abdelrahman: prevent duplicate books, borrow and return, SRS, class and architecture diagrams

Blockers:
- Ali and Abdelrahman need the contract to be merged before they can connect their work
- Live hosting may need the GitHub Student Developer Pack, which is not active yet

---

## Meeting 2: Mid-sprint check
Date: 19 December 2026  
Written by: Mazen Ayman  
Attended: Mazen, Ali, Abdelrahman

Done since last meeting:
- Contract merged (#21), so everyone could build on the same book format
- Ali: web pages and books table merged (#18, #19)
- Abdelrahman: SRS, class and architecture diagrams merged (#20)
- Mazen: SQLite database ready (#22), books are saved after restart

Plan until next meeting:
- Mazen: save author and year with validation, put the site online
- Ali: redesign the home page with counters and filters
- Abdelrahman: prevent duplicate books, borrow and return, update the SRS for the database

Blockers:
- Azure would not create an account for us, so we moved hosting to PythonAnywhere
- The test check on the database PR did not start after its base changed to main. Fixed by pulling main into the branch and pushing again

---

## Meeting 3: Phase 2 review
Date: 20 December 2026  
Written by: Mazen Ayman  
Attended: Mazen, Ali, Abdelrahman

Done since last meeting:
- All Phase 2 features merged: author and year (#24), redesign (#26), no duplicates (#27), borrow and return (#28), updated SRS and diagrams (#29)
- Site is live at https://nulibrary.pythonanywhere.com
- Automatic deployment after every merge to main (#31)
- 56 tests passing

What went well:
- Agreeing on the contract first let us work at the same time without breaking each other's code
- Small pull requests with reviews kept main working all the time

What we would do better:
- Start hosting earlier, because setting up an account took longer than expected
- Write the issue before starting the work, not after

Next:
- Record which student borrowed each book: database (#32), page (#35), logic by Abdelrahman
