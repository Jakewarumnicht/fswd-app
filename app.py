from flask import Flask, render_template, redirect, url_for, request, abort
from flask_bootstrap import Bootstrap5

# Initialze the Flask web application
app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/bookmarks")
def bookmarks():
    user_id = 1
    bookmarks = Bookmark.query.filter_by(user_id=user_id).all()
    return render_template("bookmarks.html", bookmarks=bookmarks)

@app.route("/bookmarks/delete/<int:bookmark_id>", methods=["POST"])
def remove_bookmark(bookmark_id):
    bookmark = Bookmark.query.get_or_404(bookmark_id)
    db.session.delete(bookmark)
    db.session.commit()
    return redirect(url_for("bookmarks"))
    
@app.route("/bookmarks/status/<int:bookmark_id>", methods=["POST"])
def change_status(bookmark_id):
    bookmark = Bookmark.query.get_or_404(bookmark_id)
    bookmark.status = request.form["status"]
    db.session.commit()
    return redirect(url_for("bookmarks"))

@app.route("/bookmarks/note/<int:bookmark_id>", methods=["POST"])
def change_note(bookmark_id):
    bookmark = Bookmark.query.get_or_404(bookmark_id)
    bookmark.note = request.form["note"]
    db.session.commit()
    return redirect(url_for("bookmarks"))

@app.route("/bookmarks/add/<int:job_id>", methods=["POST"])
def save_bookmark(job_id):
    user_id = 1
    bookmark = Bookmark(user_id=user_id, job_id=job_id)
    db.session.add(bookmark)
    db.session.commit()
    return redirect(url_for("bookmarks"))
# Basic configuration
app.config.from_mapping(
    SECRET_KEY='secret_key_just_for_dev_enviroment',

)

# Import db after creating app 
from db import db, StudyProgram, Skill, Company, JobPosting, Bookmark
from matching import calculate_match, rank_companies, rank_jobs

# Activate Bootstrap-Flask helper macros for templates
bootstrap = Bootstrap5(app)


# Testdaten-Befehl (flask seed-db) laden
import seed

# Import echter Stellen (flask import-jobs) laden
import importer

# Unternehmensseiten (Blueprint) anmelden
from company import company_bp
app.register_blueprint(company_bp)

# REST-API (JSON) anmelden
from api import api_bp
app.register_blueprint(api_bp)
