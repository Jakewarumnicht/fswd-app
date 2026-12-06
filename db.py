from datetime import datetime, timezone
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
db.init_app(app)

# ==========================================
# StudyProgram, Skill, Company, JobPosting
# ==========================================


#StudyProgram

class StudyProgram(db.Model):
    __tabblename__ = 'study_program'
    id = db.Column(db.Integer, primary_key=True, index=True)
    name = db.Column(db.String, nullable=False)
    skills = db.relationship('Skill', secondary='study_program_skill', back_populates='study_programs')



#User 

#Role


#StudyprogramSkill

#Skill

#Userskill

#CompanySkill

#JobSkill

#Company(Automatisch importierte Unternehmensdaten)

#Jobposting (Automatisch von der Website geholte Werkstudentenstellen)

#Bookmark (Merklsite für intressante Unternehmen)

