from flask import Flask, render_template, redirect, url_for, request, abort, flash
from flask_bootstrap import Bootstrap5
from flask_login import LoginManager, login_required, logout_user, current_user, login_user
from functools import wraps


# Initialize the Flask web application
app = Flask(__name__)

@app.route("/")
def index():

    # Admins go to their user overview
    if current_user.is_authenticated and current_user.role.name == 'admin':
   
        return redirect(url_for('admin_users'))
    return redirect(url_for("dashboard"))

# Basic configuration
app.config.from_mapping(
    SECRET_KEY='secret_key_just_for_dev_enviroment',
)


# Import db after creating app
from db import db, StudyProgram, Skill, Company, JobPosting, User, Role, Bookmark
from matching import calculate_match, rank_companies, rank_jobs
from forms import RegistrationForm, LoginForm, ProfileForm


# Activate Bootstrap-Flask helper macros for templates
bootstrap = Bootstrap5(app)


# Activate Flask-Login to manage logged-in users
login_manager = LoginManager(app)
login_manager.login_view = 'login'


# Testdaten-Befehl (flask seed-db) laden
import seed


# Loads the logged-in user from the database by the id saved in the session
@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))

# Only lets users with the given role open the page otherwise shows an error
def role_required(role_name):
    def decorator(view):
        @wraps(view)
        def wrapper(*args, **kwargs):
            if current_user.role.name != role_name:
                abort(403)
            return view(*args, **kwargs)
        return wrapper
    return decorator

# Shows our own page instead of the default error when access is denied
@app.errorhandler(403)
def forbidden(error):
    return render_template('no_access.html'), 403

# Logs the user out and sends them to the login page
@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

# Shows the registration form, study programs  come from the database
@app.route('/register', methods=['GET', 'POST'])
def register():
    # Logged-in users don't need to register again
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = RegistrationForm()
    form.study_program.choices = [(p.id, p.name) for p in db.session.execute(db.select(StudyProgram)).scalars()]

    if form.validate_on_submit():

        # Stops if the email is already registered
        existing_user = db.session.execute(
            db.select(User).where(User.email == form.email.data)
        ).scalar_one_or_none()

        if existing_user:
            form.email.errors.append('Diese E-Mail ist schon registriert.')
            return render_template('register.html', form=form)

        # Creates the new student with the data from the form
        student_role = db.session.execute(db.select(Role).where(Role.name == 'student')).scalar_one()
        user = User(email=form.email.data, name=form.name.data, semester=form.semester.data, study_program_id=form.study_program.data, role=student_role)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash('Du bist jetzt registriert! Bitte melde dich an.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html', form=form)

# Shows the login form and logs the user in if email and password are correct
@app.route('/login', methods=['GET', 'POST'])
def login():
    # Logged in users don't need to log in again
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = LoginForm()

    if form.validate_on_submit():

        user = db.session.execute(
            db.select(User).where(User.email == form.email.data)
        ).scalar_one_or_none()

        if user and user.check_password(form.password.data):
            login_user(user)
            return redirect(url_for('index'))

        form.password.errors.append('E-Mail oder Passwort ist falsch.')

    return render_template('login.html', form=form)


# Shows the profile page of the logged-in student
@app.route('/profile')
@login_required
@role_required('student')
def profile():
    return render_template('profile.html')


# Lets the logged-in student change study program, semester and skills
@app.route('/profile/edit', methods=['GET', 'POST'])
@login_required
@role_required('student')
def edit_profile():
    form = ProfileForm()

    form.study_program.choices = [
        (p.id, p.name)
        for p in db.session.execute(db.select(StudyProgram)).scalars()
    ]

    form.skills.choices = [
        (s.id, s.name)
        for s in db.session.execute(db.select(Skill)).scalars()
    ]

    if form.validate_on_submit():

        # Saves the new values for the logged-in student
        current_user.study_program_id = form.study_program.data
        current_user.semester = form.semester.data

        current_user.skills = [
            db.session.get(Skill, skill_id)
            for skill_id in form.skills.data
        ]

        db.session.commit()

        return redirect(url_for('profile'))

    # Fills the form with the current values when the page is opened
    if request.method == 'GET':
        form.study_program.data = current_user.study_program_id
        form.semester.data = current_user.semester
        form.skills.data = [
            skill.id
            for skill in current_user.skills
        ]

    return render_template('edit_profile.html', form=form)

       
# Shows all registered users, only for admins
@app.route('/admin/users')
@login_required
@role_required('admin')
def admin_users():
    users = db.session.execute(db.select(User)).scalars().all()
    return render_template('admin_users.html', users=users)

# Import echter Stellen (flask import-jobs) laden
import importer


# Unternehmensseiten (Blueprint) anmelden
from company import company_bp
app.register_blueprint(company_bp)


# This function helps to get the active student's skills
def _get_current_student_skills():
    if current_user.is_authenticated:
        return [skill.name for skill in current_user.skills]

    return []


# Student dashboard: shows top matched companies right after login
@app.route("/dashboard")
@login_required
@role_required("student")
def dashboard():
    companies = db.session.execute(db.select(Company)).scalars().all()
    student_skills = _get_current_student_skills()

    # Reuse matching.py to get matching companies sorted by score (highest first)
    matching_companies = rank_companies(
        companies,
        student_skills,
        only_matching=True,
    )

    # Show top 5 recommendations son the dashboard 
    top_matches = matching_companies[:5]
    total_open_jobs = sum(item["active_jobs_count"]for item in matching_companies)

    return render_template(
        "dashboard.html",
        top_matches=top_matches,
        total_matching_count=len(matching_companies),
        total_open_jobs=total_open_jobs,
        student_skills=student_skills,
    )


# Discovery & search page:
# filters companies from SQLite and ranks them by match score
@app.route("/entdecken")
@login_required
def discover():

    # Read optional GET filter parameters from the URL
    search_query = request.args.get("q", "").strip()
    selected_industry = request.args.get("industry", "").strip()
    selected_location = request.args.get("location", "").strip()
    selected_size = request.args.get("size", "").strip()
    selected_work_model = request.args.get("work_model", "").strip()
    only_matching = request.args.get("only_matching") == "1"

    # Build a SQLAlchemy query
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
        stmt = stmt.where(
            Company.industry == selected_industry
        )

    if selected_location:
        stmt = stmt.where(
            Company.location == selected_location
        )

    if selected_size:
        stmt = stmt.where(
            Company.size == selected_size
        )

    if selected_work_model:
        stmt = stmt.where(
            Company.jobs.any(
                db.and_(
                    JobPosting.is_active.is_(True),
                    JobPosting.work_model == selected_work_model,
                )
            )
        )

    # Execute query
    companies = db.session.execute(
        stmt
    ).scalars().all()

    # Calculate match percentages
    student_skills = _get_current_student_skills()

    ranked_companies = rank_companies(
        companies,
        student_skills,
        only_matching=only_matching,
    )

    # Collect dropdown options
    all_companies = db.session.execute(
        db.select(Company)
    ).scalars().all()

    industries = sorted({
        c.industry
        for c in all_companies
        if c.industry
    })

    locations = sorted({
        c.location
        for c in all_companies
        if c.location
    })

    sizes = sorted({
        c.size
        for c in all_companies
        if c.size
    })

    work_models = [
        "Homeoffice",
        "Hybrid",
        "Vor Ort"
    ]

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


# Company detail page
@app.route("/companies/<int:company_id>")
@login_required
def company_detail(company_id):

    # Fetch company primary key
    company = db.session.get(
        Company,
        company_id
    )

    if company is None:
        abort(404)

    student_skills = _get_current_student_skills()

    # Overall match score
    company_match = calculate_match(
        student_skills,
        company.skills
    )

    # Individual match score for jobs
    ranked_jobs = rank_jobs(
        company.jobs,
        student_skills
    )

    return render_template(
        "company_detail.html",
        company=company,
        company_match=company_match,
        ranked_jobs=ranked_jobs,
        student_skills=student_skills,
    )


# REST API
from api import api_bp
app.register_blueprint(api_bp)


# ==========================================
# Bookmarks
# ==========================================

# Shows bookmarks of the logged-in user
@app.route("/bookmarks")
@login_required
def bookmarks():
    bookmarks = Bookmark.query.filter_by(
        user_id=current_user.id
    ).all()

    return render_template(
        "bookmarks.html",
        bookmarks=bookmarks
    )


# Deletes a bookmark owned by the logged-in user
@app.route(
    "/bookmarks/delete/<int:bookmark_id>",
    methods=["POST"]
)
@login_required
def remove_bookmark(bookmark_id):
    bookmark = Bookmark.query.filter_by(
        id=bookmark_id,
        user_id=current_user.id
    ).first_or_404()

    db.session.delete(bookmark)
    db.session.commit()

    return redirect(url_for("bookmarks"))


# Changes the application status
@app.route(
    "/bookmarks/status/<int:bookmark_id>",
    methods=["POST"]
)
@login_required
def change_status(bookmark_id):
    bookmark = Bookmark.query.filter_by(
        id=bookmark_id,
        user_id=current_user.id
    ).first_or_404()

    status = request.form["status"]

    if status in ["gemerkt", "beworben", "interview", "abgelehnt"]:
        bookmark.status = status
        db.session.commit()

    return redirect(url_for("bookmarks"))


# Changes the personal note
@app.route(
    "/bookmarks/note/<int:bookmark_id>",
    methods=["POST"]
)
@login_required
def change_note(bookmark_id):
    bookmark = Bookmark.query.filter_by(
        id=bookmark_id,
        user_id=current_user.id
    ).first_or_404()

    bookmark.note = request.form["note"]
    db.session.commit()

    return redirect(url_for("bookmarks"))


# Saves a company for the logged-in user
@app.route(
    "/bookmarks/company/<int:company_id>",
    methods=["POST"]
)
@login_required
def save_company_bookmark(company_id):
    company = db.session.get(Company, company_id)

    if company is None:
        abort(404)

    # Prevents duplicate company bookmarks
    existing_bookmark = Bookmark.query.filter_by(
        user_id=current_user.id,
        company_id=company_id
    ).first()

    if existing_bookmark is None:
        bookmark = Bookmark(
            user_id=current_user.id,
            company_id=company_id
        )

        db.session.add(bookmark)
        db.session.commit()

    return redirect(url_for("bookmarks"))


# Saves the company associated with a job posting
@app.route(
    "/bookmarks/add/<int:job_id>",
    methods=["POST"]
)
@login_required
def save_bookmark(job_id):
    job = db.session.get(JobPosting, job_id)

    if job is None:
        abort(404)

    # Checks if the company is already saved
    existing_bookmark = Bookmark.query.filter_by(
        user_id=current_user.id,
        company_id=job.company_id
    ).first()

    if existing_bookmark is None:
        bookmark = Bookmark(
            user_id=current_user.id,
            company_id=job.company_id
        )

        db.session.add(bookmark)
        db.session.commit()

    return redirect(url_for("bookmarks"))
