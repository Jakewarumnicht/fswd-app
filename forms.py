from flask_wtf import FlaskForm
from wtforms import EmailField, PasswordField, SubmitField, SelectField, IntegerField
from wtforms.validators import DataRequired, EqualTo, Length, NumberRange



# Form for creating a new student account
class RegistrationForm(FlaskForm):
    email = EmailField('E-Mail', validators=[DataRequired()])
    password = PasswordField('Passwort', validators=[DataRequired(), Length(min=8)])    
    confirm_password = PasswordField('Passwort wiederholen', validators=[DataRequired(), EqualTo('password')])
    study_program = SelectField('Studiengang', coerce=int, validators=[DataRequired()])
    semester = IntegerField('Fachsemester', validators=[DataRequired(), NumberRange(min=1, max=20)])
    submit = SubmitField('Registrieren')
    