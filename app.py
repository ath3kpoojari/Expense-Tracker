"""
Student Expense Tracker
-----------------------
A simple web app to record daily expenses and see where your money goes.

Tech: Python, Flask (web), SQLite (database), HTML/CSS/JS (frontend)
Concepts shown: CRUD, SQL, routes, templates, input validation
"""

import sqlite3
from datetime import date
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "change-this-secret-key"  # needed for flash messages

DATABASE = "expenses.db"
CATEGORIES = ["Food", "Travel", "Books", "Shopping", "Entertainment", "Bills", "Other"]


# ---------- Database helpers ----------
def get_db():
    """Open a connection to the SQLite database."""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row  # lets us use row["title"] instead of row[1]
    return conn


def init_db():
    """Create the expenses table if it does not exist."""
    conn = get_db()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS expenses (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            title    TEXT    NOT NULL,
            amount   REAL    NOT NULL,
            category TEXT    NOT NULL,
            date     TEXT    NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


def validate(title, amount, category, expense_date):
    """Check the form data. Return (clean_amount, error_message)."""
    if not title.strip():
        return None, "Title cannot be empty."
    try:
        amount = float(amount)
    except ValueError:
        return None, "Amount must be a number."
    if amount <= 0:
        return None, "Amount must be greater than 0."
    if category not in CATEGORIES:
        return None, "Please choose a valid category."
    if not expense_date:
        return None, "Please choose a date."
    return amount, None


# ---------- Routes ----------
@app.route("/")
def index():
    """Home page: list expenses, totals and chart data."""
    selected = request.args.get("category", "All")

    conn = get_db()
    if selected != "All" and selected in CATEGORIES:
        rows = conn.execute(
            "SELECT * FROM expenses WHERE category = ? ORDER BY date DESC, id DESC",
            (selected,),
        ).fetchall()
    else:
        selected = "All"
        rows = conn.execute(
            "SELECT * FROM expenses ORDER BY date DESC, id DESC"
        ).fetchall()

    # Total of what is shown on screen
    total = sum(r["amount"] for r in rows)

    # Category-wise totals for the chart (GROUP BY)
    by_category = conn.execute(
        "SELECT category, SUM(amount) AS total FROM expenses GROUP BY category"
    ).fetchall()

    # This month's total
    month_prefix = date.today().strftime("%Y-%m")
    month_total = conn.execute(
        "SELECT COALESCE(SUM(amount), 0) FROM expenses WHERE date LIKE ?",
        (month_prefix + "%",),
    ).fetchone()[0]
    conn.close()

    return render_template(
        "index.html",
        expenses=rows,
        total=total,
        month_total=month_total,
        categories=CATEGORIES,
        selected=selected,
        chart_labels=[r["category"] for r in by_category],
        chart_values=[r["total"] for r in by_category],
        today=date.today().isoformat(),
    )


@app.route("/add", methods=["POST"])
def add():
    """Create: add a new expense."""
    title = request.form.get("title", "")
    amount, error = validate(
        title,
        request.form.get("amount", ""),
        request.form.get("category", ""),
        request.form.get("date", ""),
    )
    if error:
        flash(error, "error")
        return redirect(url_for("index"))

    conn = get_db()
    conn.execute(
        "INSERT INTO expenses (title, amount, category, date) VALUES (?, ?, ?, ?)",
        (title.strip(), amount, request.form["category"], request.form["date"]),
    )
    conn.commit()
    conn.close()
    flash("Expense added!", "success")
    return redirect(url_for("index"))


@app.route("/edit/<int:expense_id>", methods=["GET", "POST"])
def edit(expense_id):
    """Update: change an existing expense."""
    conn = get_db()
    expense = conn.execute(
        "SELECT * FROM expenses WHERE id = ?", (expense_id,)
    ).fetchone()
    if expense is None:
        conn.close()
        flash("Expense not found.", "error")
        return redirect(url_for("index"))

    if request.method == "POST":
        title = request.form.get("title", "")
        amount, error = validate(
            title,
            request.form.get("amount", ""),
            request.form.get("category", ""),
            request.form.get("date", ""),
        )
        if error:
            conn.close()
            flash(error, "error")
            return redirect(url_for("edit", expense_id=expense_id))

        conn.execute(
            "UPDATE expenses SET title=?, amount=?, category=?, date=? WHERE id=?",
            (title.strip(), amount, request.form["category"], request.form["date"], expense_id),
        )
        conn.commit()
        conn.close()
        flash("Expense updated!", "success")
        return redirect(url_for("index"))

    conn.close()
    return render_template("edit.html", expense=expense, categories=CATEGORIES)


@app.route("/delete/<int:expense_id>", methods=["POST"])
def delete(expense_id):
    """Delete: remove an expense."""
    conn = get_db()
    conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
    conn.close()
    flash("Expense deleted.", "success")
    return redirect(url_for("index"))


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
