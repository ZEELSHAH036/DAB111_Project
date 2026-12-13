import os
import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

base_dir = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(base_dir, "..", "database", "customers.db")


def get_db_connection():
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/data", methods=["GET", "POST"])
def data():
    conn = get_db_connection()

    if request.method == "POST":
        customer_id = int(request.form["customer_id"])
        gender = request.form["gender"]
        age = int(request.form["age"])
        income = int(request.form["income"])
        score = int(request.form["score"])

        conn.execute(
            "INSERT INTO customers (CustomerID, Gender, Age, Annual_Income, Spending_Score) VALUES (?, ?, ?, ?, ?)",
            (customer_id, gender, age, income, score),
        )
        conn.commit()
        conn.close()
        return redirect(url_for("data"))

    search_gender = request.args.get("gender", "").strip()
    if search_gender:
        rows = conn.execute(
            "SELECT * FROM customers WHERE LOWER(Gender) = LOWER(?)",
            (search_gender,),
        ).fetchall()
    else:
        rows = conn.execute("SELECT * FROM customers").fetchall()

    conn.close()
    return render_template("data.html", customers=rows, search_gender=search_gender)


if __name__ == "__main__":
    app.run(debug=True)