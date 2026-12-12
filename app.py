from flask import Flask, render_template, redirect, url_for, request, abort
from flask_bootstrap import Bootstrap5

# Initialze the Flask web application
app = Flask(__name__)

# Basic configuration
app.config.from_mapping(
    SECRET_KEY='secret_key_just_for_dev_enviroment',

)

# Import db after creating app 
from db import db, StudyProgram, Skill, Company, JobPosting
from matching import calculate_match, rank_companies, rank_jobs

# Activate Bootstrap-Flask helper macros for templates
bootstrap = Bootstrap5(app)


# Testdaten-Befehl (flask seed-db) laden
import seed

# Unternehmensseiten (Blueprint) anmelden
from company import company_bp
app.register_blueprint(company_bp)


# This function helps to get the acitve student's skills.

def _get_current_student_skills():
    # Testing shortcut
    query_skills = request.args.getlist("skill")
    if query_skills:
        return query_skills

    # Default demo skills while atuthenfication is not yet integrated
    return ["Python", "Datenanalyse", "Datenbanken"]

# Redirect root URL to /entdecken
@app.route("/")
def index():
    return redirect(url_for("discover"))


# Discovery & search page: filters companies from SQLite and ranks them by match socre
@app.route("/entdecken")
def discover():
    # Read optional Get filter parameters from the url
    search_query = request.args.get("q", "").strip()
    selected_industry = request.args.get("industry", "").strip()
    selected_location = request.args.get("location", "").strip()
    selected_size = request.args.get("size", "").strip()
    selected_work_model = request.args.get("work_model", "").strip()
    only_matching = request.args.get("only_matching") == "1"

    