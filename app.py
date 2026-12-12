
from flask import Flask, render_template

from database import (
    get_db_connection,
    create_table,
    insert_sample_data
)

app = Flask(__name__)


# Dashboard route
@app.route("/")
def home():
    return render_template("index.html")


# Services route
@app.route("/services")
def services():
    return render_template("services.html")


# About route
@app.route("/about")
def about():
    return render_template("about.html")


# Tasks route - Retrieve records from SQLite
@app.route("/tasks")
def tasks():
    conn = get_db_connection()

    records = conn.execute(
        "SELECT * FROM tasks"
    ).fetchall()

    conn.close()

    return render_template(
        "tasks.html",
        tasks=records
    )


# Application and database health check
@app.route("/health")
def health():
    try:
        conn = get_db_connection()
        conn.execute("SELECT 1")
        conn.close()

        return {
            "status": "healthy",
            "application": "cloudops-platform",
            "database": "connected"
        }, 200

    except Exception as e:
        return {
            "status": "unhealthy",
            "error": str(e)
        }, 500


if __name__ == "__main__":

    app.run(host="0.0.0.0", port=5000)
    create_table()
    insert_sample_data()

    app.run(debug=True)
