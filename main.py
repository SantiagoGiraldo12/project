from flask import Flask, Request, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

@app.route("/")
def main():
    return render_template("index.html")

app.run(debug=True)