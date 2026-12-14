from flask import Flask, render_template, redirect, url_for, request, abort
from flask_bootstrap import Bootstrap5
from flask_login import LoginManager, login_required, logout_user, current_user
from functools import wraps

# Initialze the Flask web application
app = Flask(__name__)

# Basic configuration
app.config.from_mapping(
    SECRET_KEY='secret_key_just_for_dev_enviroment',

)

# Import db after creating app 
from db import db, StudyProgram, Skill, Company, JobPosting, User
from matching import calulate_match, rank_companies, rank_jobs

# Activate Bootstrap-Flask helper macros for templates
bootstrap = Bootstrap5(app)

# Activate Flask-Login to manage logged-in users
login_manager = LoginManager(app)
login_manager.login_view = 'login'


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

# Logs the user out and sends them to the login page
@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))
