import click
from app import app
from db import db, Skill, Company, JobPosting, StudyProgram, Role, User


@click.command('seed-db')
def seed():
    with app.app_context():
        skills = {}
        for name in [
            # Programmierung und Softwareentwicklung
            'Python', 'Java', 'JavaScript', 'TypeScript', 'HTML', 'React', 'Angular', 'Docker', 'Kotlin',
            # Daten und Analyse
            'SQL', 'Power BI', 'Tableau', 'Datenanalyse', 'Statistik', 'Machine Learning', 'Datenbank',
            # Business und Wirtschaft
            'Controlling', 'Buchhaltung', 'Rechnungswesen', 'Projektmanagement', 'Prozessmanagement', 'Vertrieb', 'Personalmanagement', 'Recruiting',
            # Marketing und Design
            'Marketing', 'Online-Marketing', 'Social Media', 'Content', 'Suchmaschinenoptimierung', 'SEO', 'Google Analytics', 'Figma', 'Canva',
            # Office
            'Excel', 'PowerPoint', 'Microsoft Word', 'Microsoft 365',
            # Soft Skills
            'Teamfähig', 'Kommunikation', 'Selbstständig', 'Eigeninitiative', 'Analytisch', 'Zuverlässig', 'Strukturiert',
            # Sprachen
            'Englisch', 'Französisch', 'Spanisch',
        ]:
            skills[name] = Skill(name=name)
            db.session.add(skills[name])
          
        db.session.add(Company(
            name='TechNova GmbH',
            description='Softwareentwicklung für kleine und mittlere Unternehmen',
            industry='IT',
            location='Berlin',
            size='10-49',
            founded_year=2016,
            website_url='https://www.technova.example',
            career_email='jobs@technova.example',
            skills=[skills['Python'], skills['Java'], skills['SQL']],
            jobs=[JobPosting(title='Werkstudent Softwareentwicklung', work_model='Hybrid', hours_max=20, apply_url='https://www.technova.example/jobs', skills=[skills['Python'], skills['SQL']])],
        ))
        db.session.add(Company(
            name='Datenwerk AG',
            description='Datenanalyse und Business Intelligence für den Handel',
            industry='IT',
            location='Hamburg',
            size='250-999',
            founded_year=2009,
            website_url='https://www.datenwerk.example',
            career_email='karriere@datenwerk.example',
            skills=[skills['Python'], skills['SQL'], skills['Excel']],
            jobs=[JobPosting(title='Werkstudent Data Analytics', work_model='Vor Ort', hours_max=16, apply_url='https://www.datenwerk.example/jobs', skills=[skills['Python'], skills['SQL'], skills['Excel']])],
        ))
        db.session.add(Company(
            name='Kreativhafen GmbH',
            description='Digitalagentur für Online-Marketing und Social Media',
            industry='Marketing',
            location='Berlin',
            size='1-9',
            founded_year=2020,
            website_url='https://www.kreativhafen.example',
            career_email='jobs@kreativhafen.example',
            skills=[skills['Marketing'], skills['Excel']],
        ))
        db.session.add(Company(
            name='FinTrust Solutions GmbH',
            description='Software für Buchhaltung und Finanzplanung',
            industry='Finanzen',
            location='München',
            size='50-249',
            founded_year=2013,
            website_url='https://www.fintrust.example',
            career_email='jobs@fintrust.example',
            skills=[skills['Java'], skills['SQL'], skills['Excel']],
            jobs=[JobPosting(title='Werkstudent Java-Entwicklung', work_model='Homeoffice', hours_max=20, apply_url='https://www.fintrust.example/jobs', skills=[skills['Java'], skills['SQL']])],
        ))

        
        # Study programs, roles and test users for login and registration
        programs = {}
        for name in [
            # Wirtschaft
            'BWL', 'VWL', 'Wirtschaftswissenschaften', 'International Business', 'Wirtschaftspsychologie', 'Wirtschaftsinformatik', 'Wirtschaftsingenieurwesen',
            # Informatik und IT
            'Informatik', 'Angewandte Informatik', 'Medieninformatik', 'Data Science', 'IT-Sicherheit',
            # Ingenieurwesen und Technik
            'Maschinenbau', 'Elektrotechnik', 'Mechatronik', 'Bauingenieurwesen', 'Fahrzeugtechnik', 'Umwelttechnik', 'Architektur',
            # Naturwissenschaften und Mathematik
            'Mathematik', 'Statistik', 'Physik', 'Chemie', 'Biologie', 'Biotechnologie',
            # Medien und Kommunikation
            'Medienwissenschaften', 'Kommunikationswissenschaften', 'Medienmanagement', 'Kommunikationsdesign', 'Journalismus',
            # Sozial- und Geisteswissenschaften
            'Psychologie', 'Soziologie', 'Politikwissenschaften', 'Erziehungswissenschaften', 'Soziale Arbeit',
            # Recht
            'Rechtswissenschaften', 'Wirtschaftsrecht',
            # Gesundheit
            'Medizin', 'Gesundheitsmanagement', 'Gesundheitswissenschaften',
            # Sonstiges
            'Sonstiges',
        ]:
            programs[name] = StudyProgram(name=name)
            db.session.add(programs[name])

        student_role = Role(name='student')
        admin_role = Role(name='admin')
        db.session.add_all([student_role, admin_role])

        student = User(email='student@test.de', name='Max Mustermann', semester=3, role=student_role, study_program=programs['Wirtschaftsinformatik'], skills=[skills['Python'], skills['SQL']])
        student.set_password('student123')
        admin = User(email='admin@test.de', name='Admin', role=admin_role)
        admin.set_password('admin123')
        db.session.add_all([student, admin])

        db.session.commit()
    click.echo('Testdaten angelegt.')


app.cli.add_command(seed)