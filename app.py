from flask import Flask, render_template
from flask_bootstrap import Boostrap5

app = Flask(__name__)
app.config.from_mapping(
    SECRET_KEY='secret_key_just_for_dev_enviroment',

)

from db import db, StudyProgram, Skill, Company, JobPosting

boostrap = Boostrap5(app)

