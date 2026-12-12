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

    # Build a SQLAlchemy query and chain wehere filters only if selected
    stmt = db.select(Company)

    if search_query:
        pattern = f"%{search_query}%"
        stmt = stmt.where(
        db.or_(
            Company.name.ilike(pattern),
            Company.description.ilike(pattern),
        )
    )
        
    if selected_industry:
        stmt = stmt.where(Company.industry == selected_industry)

    if selected_location:
        stmt = stmt.where(Company.location == selected_location)

    if selected_size:
        stmt = stmt.where(Company.size == selected_size)

    if selected_work_model:
        stmt = stmt.where(
            Company.jobs.any(
                db.and_(
                    JobPosting.is_active.is_(True),
                    JobPosting.work_model == selected_work_model,
                )
            )
        )

    # Excute the query and retrieve matching Company objects as a Python list
    companies = db.session.execute(stmt).scalars().all()


    # Calculate match percentages and sort campanies using matching.py
    student_skills = _get_current_student_skills()
    ranked_companies = ranked_companies(
        companies,
        student_skills,
        only_matching=only_matching,
)

    # Collect unique dropdown options from all companies in the database
    all_companies = db.session.execute(db.select(Company)).scalars().all()
    industries = sorted({c.industry for c in all_companies if c.industry})
    locations = sorted({c.location for c in all_companies if c.location})
    sizes = sorted({c.size for c in all_companies if c.size})
    work_models = ["Homeoffice", "Hybrid", "Vor Ort"]

    return render_template(
    "entdecken.html",
    ranked_companies=ranked_companies,
    student_skills=student_skills,
    industries=industries,
    locations=locations,
    sizes=sizes,
    work_models=work_models,
    filters={
        "q": search_query,
        "industry": selected_industry,
        "location": selected_location,
        "size": selected_size,
        "work_model": selected_work_model,
        "only_matching": only_matching,
    },
)

# Company detail page. 
@app.route("/companies/<int:company_id>")
def company_detail(company_id):
    # Fetch company primary key. Return 404 Not Found if ID does not exist
    company = db.session.get(Company, company_id)
    if company is None:
        abort(404)

    student_skills = _get_current_student_skills()

    # Overall match score + matched/missing skills for the company
    company_match = calculate_match(student_skills, company_skills)

    # Individual match score for each active working-student position
    ranked_jobs = ranked_jobs(company.jobs, student_skills)

    return render_template(
        "company_detail.html",
        company=company,
        company_match=company_match,
        ranked_jobs=ranked_jobs,
        student_skills=student_skills,
    )
