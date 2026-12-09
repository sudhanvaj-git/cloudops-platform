
from flask import Flask, render_template

app = Flask(__name__)


# Dashboard route
@app.route("/")
def home():
    return render_template("dashboard.html")


# Services route
@app.route("/services")
def services():
    return render_template("services.html")


# About route
@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)

#Git_changes
