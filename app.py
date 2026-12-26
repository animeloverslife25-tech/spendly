from flask import Flask, render_template, request, redirect, url_for

from database.db import get_db, init_db, seed_db

app = Flask(__name__)
app.secret_key = "dev"

# Initialize database on startup
init_db()
seed_db()


# ------------------------------------------------------------------ #
# Routes                                                             #
# ------------------------------------------------------------------ #

@app.route("/")
def landing():
    return render_template("landing.html")


@app.route("/register")
def register():
    return render_template("register.html")


@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/terms")
def terms():
    return render_template("terms.html")


@app.route("/privacy")
def privacy():
    return render_template("privacy.html")


# ------------------------------------------------------------------ #
# Database Routes (students will implement)                       #
# ------------------------------------------------------------------ #

@app.route("/logout")
def logout():
    return "Logout — coming in Step 3"


@app.route("/profile")
def profile():
    return "Profile page — coming in Step 4"


@app.route("/expenses/add", methods=["GET", "POST"])
def add_expense():
    if request.method == "POST":
        user_id = 1  # Would be determined by session in real app
        category = request.form["category"]
        amount = float(request.form["amount"])
        description = request.form["description"]
        date = request.form["date"]

        conn = get_db()
        conn.execute(
            "INSERT INTO expenses (user_id, category, amount, description, date) "
            "VALUES (?, ?, ?, ?, ?)",
            (user_id, category, amount, description, date)
        )
        conn.commit()
        conn.close()
        return redirect(url_for("landing"))

    return render_template("add_expense.html")


@app.route("/expenses/<int:id>/edit", methods=["GET", "POST"])
def edit_expense(id):
    conn = get_db()
    expense = conn.execute(
        "SELECT * FROM expenses WHERE id = ?", (id,)
    ).fetchone()
    conn.close()

    if request.method == "POST":
        category = request.form["category"]
        amount = float(request.form["amount"])
        description = request.form["description"]
        date = request.form["date"]

        conn = get_db()
        conn.execute(
            "UPDATE expenses SET category = ?, amount = ?, description = ?, date = ? "
            "WHERE id = ?",
            (category, amount, description, date, id)
        )
        conn.commit()
        conn.close()
        return redirect(url_for("landing"))

    return render_template("edit_expense.html", expense=expense)


@app.route("/expenses/<int:id>/delete", methods=["POST"])
def delete_expense(id):
    conn = get_db()
    conn.execute("DELETE FROM expenses WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("landing"))


if __name__ == "__main__":
    app.run(debug=True, port=5001)
