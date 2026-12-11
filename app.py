from flask import Flask, render_template, redirect, url_for, request
from db import create_bookmark_table, get_bookmarks, delete_bookmark, update_bookmark_status, update_bookmark_note, add_bookmark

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
    
@app.route("/bookmarks/status/<int:bookmark_id>", methods=["POST"])
def change_status(bookmark_id):
    status = request.form["status"]
    update_bookmark_status(bookmark_id, status)
    return redirect(url_for("bookmarks"))

@app.route("/bookmarks/note/<int:bookmark_id>", methods=["POST"])
def change_note(bookmark_id):
    note = request.form["note"]
    update_bookmark_note(bookmark_id, note)
    return redirect(url_for("bookmarks"))

@app.route("/bookmarks/add/<int:job_id>", methods=["POST"])
def save_bookmark(job_id):
    user_id = 1
    add_bookmark(user_id, job_id)
    return redirect(url_for("bookmarks"))
