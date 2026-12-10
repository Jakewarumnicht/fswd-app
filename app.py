from flask import Flask, render_template
from db import create_bookmark_table

app = Flask(__name__)
create_bookmark_table()

@app.route("/")
def index():
    return render_template("index.html")
