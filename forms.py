from flask_wtf import FlaskForm
from wtforms import StringField, EmailField, PasswordField, SubmitField, SelectField, IntegerField, SelectMultipleField
from wtforms.validators import DataRequired, EqualTo, Length, NumberRange, Email
from wtforms.widgets import ListWidget, CheckboxInput


# Form for creating a new student account
class RegistrationForm(FlaskForm):
    email = EmailField('E-Mail', validators=[DataRequired(), Email(message='Bitte gib eine gültige E-Mail-Adresse ein.')]) 
    name = StringField('Name', validators=[DataRequired()])
    password = PasswordField('Passwort', validators=[DataRequired(), Length(min=8)])    
    confirm_password = PasswordField('Passwort wiederholen', validators=[DataRequired(), EqualTo('password')])
    study_program = SelectField('Studiengang', coerce=int, validators=[DataRequired()])
    semester = IntegerField('Fachsemester', validators=[DataRequired(), NumberRange(min=1, max=20)])
    submit = SubmitField('Registrieren')



# Form for logging in with email and password
class LoginForm(FlaskForm):
    email = EmailField(
        'E-Mail',
        validators=[DataRequired()],
        render_kw={'placeholder': 'name@beispiel.de'}
    )
    password = PasswordField('Passwort', validators=[DataRequired()])
    submit = SubmitField('Anmelden')


# Form for editing the study program, semester and skills of a student
class ProfileForm(FlaskForm):
    study_program = SelectField(
        'Studiengang',
        coerce=int,
        validators=[DataRequired()]
    )
    semester = IntegerField(
        'Fachsemester',
        validators=[DataRequired(), NumberRange(min=1, max=20)]
    )
    skills = SelectMultipleField(
        'Schlagwörter',
        coerce=int,
        widget=ListWidget(prefix_label=False),
        option_widget=CheckboxInput()
    )
    submit = SubmitField('Änderungen speichern')