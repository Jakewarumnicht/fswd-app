
from datetime import datetime, timezone
import click
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from app import app
from werkzeug.security import generate_password_hash, check_password_hash

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///uni2work.sqlite'

db = SQLAlchemy()
db.init_app(app)

# ==========================================
# StudyProgram, Skill, Company, JobPosting
# ==========================================

# StudyProgram table
class StudyProgram(db.Model):
    __tablename__ = 'study_program'
    id = db.Column(db.Integer, primary_key=True, index=True)
    name = db.Column(db.String, nullable=False)
    skills = db.relationship('Skill', secondary='study_program_skill', back_populates='study_programs')
    users = db.relationship('User', back_populates='study_program')


# Skill table
class Skill(db.Model):
    __tablename__ = 'skill'
    id = db.Column(db.Integer, primary_key=True, index=True)
    name = db.Column(db.String, nullable=False)
    study_programs = db.relationship(StudyProgram, secondary='study_program_skill', back_populates='skills')
    companies = db.relationship('Company', secondary='company_skill', back_populates='skills')
    jobs = db.relationship('JobPosting', secondary='job_skill', back_populates='skills')
    users = db.relationship('User', secondary='user_skill', back_populates='skills')


# Company table
class Company(db.Model):
    __tablename__ = 'company'
    id = db.Column(db.Integer, primary_key=True, index=True)
    name = db.Column(db.String, nullable=False)
    description = db.Column(db.Text)
    industry = db.Column(db.String)
    location = db.Column(db.String)
    size = db.Column(db.String)
    founded_year = db.Column(db.Integer)
    website_url = db.Column(db.String)
    career_email = db.Column(db.String)
    last_synced_at = db.Column(db.DateTime)
    jobs = db.relationship('JobPosting', back_populates='company')
    skills = db.relationship(Skill, secondary='company_skill', back_populates='companies')

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'industry': self.industry,
            'location': self.location,
            'size': self.size,
            'founded_year': self.founded_year,
            'website_url': self.website_url,
            'career_email': self.career_email,
            'skills': [skill.name for skill in self.skills],
        }


# Job postings imported from company websites
class JobPosting(db.Model):
    __tablename__ = 'job_posting'
    id = db.Column(db.Integer, primary_key=True, index=True)
    company_id = db.Column(db.Integer, db.ForeignKey('company.id'), nullable=False)
    title = db.Column(db.String, index=True)
    description = db.Column(db.Text)
    work_model = db.Column(db.String)
    hours_min = db.Column(db.Integer)
    hours_max = db.Column(db.Integer)
    min_semester = db.Column(db.Integer)
    apply_url = db.Column(db.String)
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    company = db.relationship(Company, back_populates='jobs')
    skills = db.relationship(Skill, secondary='job_skill', back_populates='jobs')

    def to_dict(self):
        return {
            'id': self.id,
            'company_id': self.company_id,
            'company': self.company.name,
            'title': self.title,
            'description': self.description,
            'work_model': self.work_model,
            'hours_min': self.hours_min,
            'hours_max': self.hours_max,
            'min_semester': self.min_semester,
            'apply_url': self.apply_url,
            'is_active': self.is_active,
            'skills': [skill.name for skill in self.skills],
        }


# ==========================================
# Role, User (Authentication)
# ==========================================

# User roles used for access control
class Role(db.Model):
    __tablename__ = 'role'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False, unique=True)
    users = db.relationship('User', back_populates='role')


# Registered users of the platform
class User(UserMixin, db.Model):
    __tablename__ = 'user'
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String, nullable=False, unique=True)
    name = db.Column(db.String, nullable=False)
    password_hash = db.Column(db.String, nullable=False)
    semester = db.Column(db.Integer)
    role_id = db.Column(db.Integer, db.ForeignKey('role.id'), nullable=False)
    role = db.relationship('Role', back_populates='users')
    study_program_id = db.Column(db.Integer, db.ForeignKey('study_program.id'))
    study_program = db.relationship('StudyProgram', back_populates='users')
    skills = db.relationship('Skill', secondary='user_skill', back_populates='users')

    def set_password(self, password):
        # Saves only the hash, never the plain password
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        # Compares the entered password with the saved hash
        return check_password_hash(self.password_hash, password)


# Bookmark table for saved companies and job postings
class Bookmark(db.Model):
    __tablename__ = 'bookmark'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    company_id = db.Column(db.Integer, db.ForeignKey('company.id'), nullable=False)
    job_id = db.Column(db.Integer, db.ForeignKey('job_posting.id'), nullable=True)
    status = db.Column(db.String, default='gemerkt')
    note = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.now)

    # Connects the bookmark to its company
    company = db.relationship('Company')

    # Connects the bookmark to an optional job posting
    job = db.relationship('JobPosting')


# ==========================================
# Join Tables
# ==========================================

study_program_skill = db.Table(
    'study_program_skill',
    db.Column('study_program_id', db.Integer, db.ForeignKey('study_program.id'), primary_key=True),
    db.Column('skill_id', db.Integer, db.ForeignKey('skill.id'), primary_key=True)
)

company_skill = db.Table(
    'company_skill',
    db.Column('company_id', db.Integer, db.ForeignKey('company.id'), primary_key=True),
    db.Column('skill_id', db.Integer, db.ForeignKey('skill.id'), primary_key=True)
)

job_skill = db.Table(
    'job_skill',
    db.Column('job_id', db.Integer, db.ForeignKey('job_posting.id'), primary_key=True),
    db.Column('skill_id', db.Integer, db.ForeignKey('skill.id'), primary_key=True)
)

# Skills a student selected in the profile
user_skill = db.Table(
    'user_skill',
    db.Column('user_id', db.Integer, db.ForeignKey('user.id'), primary_key=True),
    db.Column('skill_id', db.Integer, db.ForeignKey('skill.id'), primary_key=True)
)


@click.command('init-db')
def init():
    with app.app_context():
        db.drop_all()
        db.create_all()
    click.echo('Database has been initialized.')


app.cli.add_command(init)
