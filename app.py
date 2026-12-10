from flask import Flask, render_template, redirect, url_for, request
from db import create_bookmark_table, get_bookmarks, delete_bookmark

app = Flask(__name__)
create_bookmark_table()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/bookmarks")
def bookmarks():
    user_id = 1
    bookmarks = get_bookmarks(user_id)
    return render_template("bookmarks.html", bookmarks=bookmarks)

@app.route("/bookmarks/delete/<int:bookmark_id>", methods=["POST"])
def remove_bookmark(bookmark_id):
    delete_bookmark(bookmark_id)
    return redirect(url_for("bookmarks"))
