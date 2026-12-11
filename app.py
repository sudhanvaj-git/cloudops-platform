
from flask import Flask, render_template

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

# About Health
@app.route("/health")
def health():
    return {
        "status": "healthy",
        "application": "cloudops-platform"
    }, 200

# About Task
@app.route("/tasks")
def tasks():
    return {
        "tasks": [],
        "message": "Tasks endpoint is working"
    }, 200

if __name__ == "__main__":
    app.run(debug=True)


#Database

from database import get_db_connection, create_table

create_table()
insert_sample_data()

from database import (
    get_db_connection,
    create_table,
    insert_sample_data
)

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


@app.route("/health")
def health():

    try:
        conn = get_db_connection()

        conn.execute("SELECT 1")

        conn.close()

        return {
            "status": "healthy",
            "database": "connected"
        }, 200

    except Exception as e:

        return {
            "status": "unhealthy",
            "error": str(e)
        }, 500
