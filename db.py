from datetime import datetime, timezone
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
db.init_app(app)

# ==========================================
# StudyProgram, Skill, Company, JobPosting
# ==========================================


#StudyProgram Table
class StudyProgram(db.Model):
    __tabblename__ = 'study_program'
    id = db.Column(db.Integer, primary_key=True, index=True)
    name = db.Column(db.String, nullable=False)
    skills = db.relationship('Skill', secondary='study_program_skill', back_populates='study_programs')

#Skill table
class Skill(db.Model):
    __tablename__ = 'skill'
    id = db.Coulmn(db.Integer, primary_key=True, index=True)
    name = db.Column(db.String, nullable=False)
    study_program_id = db.relationship(StudyProgram, secondary='study_program_skill', back_populates='skills')
    companies = db.relationship('company', secondary='company_skill', back_populates='skills')
    jobs = db.relationship('JobPosting', secondary='job_skill', back_populates='skills')


#Company table(Automatisch importierte Unternehmensdaten)
class Company(db.model):
    __tablename__ = 'company'
    id = db.Coulmn(db.Integer, primary_key=True, index=True)
    name  = db.Column(db.String, nullable=False)
    description = db.Column(db.Text)
    industry = db.Column(db.String)
    location = db.Column(db.String)
    size = db.Column(db.String)
    founded_year = db.Coulmn(db.Integer)
    website_url = db.Column(db.String)
    career_email = db.Column(db.String)
    last_synced_at = db.Column(db.Datetime)
    jobs = db.relationship
    skills = db.relationship


#User 

#Role


#StudyprogramSkill



#Userskill

#CompanySkill

#JobSkill


#Jobposting (Automatisch von der Website geholte Werkstudentenstellen)

#Bookmark (Merklsite für intressante Unternehmen)

