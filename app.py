"""Flask web interface for the Library Management System (Phase 2).

add_book, get_books, search_book, delete_book, borrow_book, return_book.
"""
from datetime import date

from flask import Flask, flash, redirect, render_template, request, url_for

from library import Library
from deploy import deploy_bp


def create_app(library=None):
    app = Flask(__name__)
    app.secret_key = "library-phase-2"  # needed for flash messages
    app.library = library if library is not None else Library()
    app.register_blueprint(deploy_bp)

    def title_from_form():
        return request.form.get("title", "").strip()

    @app.route("/", methods=["GET"])
    def index():
        books = sorted(app.library.get_books(), key=lambda b: b["title"].lower())
        borrowed = sum(1 for book in books if book["borrowed"])
        return render_template(
            "index.html",
            books=books,
            total=len(books),
            available=len(books) - borrowed,
            borrowed=borrowed,
            this_year=date.today().year,
        )

    @app.route("/add", methods=["POST"])
    def add():
        title = title_from_form()
        author = request.form.get("author", "").strip()
        year_text = request.form.get("year", "").strip()

        if not title:
            flash("Please enter a title.", "error")
            return redirect(url_for("index"))

        year = None
        if year_text:
            this_year = date.today().year
            if not year_text.isdigit() or not 1 <= int(year_text) <= this_year:
                flash(f"Year must be a number between 1 and {this_year}.", "error")
                return redirect(url_for("index"))
            year = int(year_text)

        if app.library.add_book(title, author, year):
            flash(f"Book added: {title}", "success")
        else:
            flash(f"Could not add \"{title}\": it is already in the library.", "error")
        return redirect(url_for("index"))

    @app.route("/delete", methods=["POST"])
    def delete():
        title = title_from_form()
        if app.library.delete_book(title):
            flash(f"Book deleted: {title}", "success")
        else:
            flash(f"Book not found: {title}", "error")
        return redirect(url_for("index"))

    @app.route("/search", methods=["GET"])
    def search():
        title = request.args.get("title", "").strip()
        if not title:
            flash("Please enter a title to search for.", "error")
        elif app.library.search_book(title):
            flash(f"Found: \"{title}\" is in the library.", "success")
        else:
            flash(f"Book not found: {title}", "error")
        return redirect(url_for("index"))

    @app.route("/borrow", methods=["POST"])
    def borrow():
        title = title_from_form()
        borrower_id = request.form.get("borrower_id", "").strip()
        if not borrower_id:
            flash(f"Please enter the student ID to borrow \"{title}\".", "error")
            return redirect(url_for("index"))
        if app.library.borrow_book(title, borrower_id):
            flash(f"Book borrowed: {title} (student ID {borrower_id})", "success")
        else:
            flash(f"Could not borrow \"{title}\": not found or already borrowed.", "error")
        return redirect(url_for("index"))

    @app.route("/return", methods=["POST"])
    def return_():
        title = title_from_form()
        if app.library.return_book(title):
            flash(f"Book returned: {title}", "success")
        else:
            flash(f"Could not return \"{title}\": not found or not borrowed.", "error")
        return redirect(url_for("index"))

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
