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

# Import echter Stellen (flask import-jobs) laden
import importer

# Unternehmensseiten (Blueprint) anmelden
from company import company_bp
app.register_blueprint(company_bp)

# REST-API (JSON) anmelden
from api import api_bp
app.register_blueprint(api_bp)