import click
from app import app
from db import db, Skill, Company


@click.command('seed-db')
def seed():
    with app.app_context():
        for name in ['Python', 'Java', 'SQL', 'Marketing', 'Excel']:
            db.session.add(Skill(name=name))
        
        db.session.add(Company(
            name='TechNova GmbH',
            description='Softwareentwicklung für kleine und mittlere Unternehmen',
            industry='IT',
            location='Berlin',
            size='10-49',
            founded_year=2016,
            website_url='https://www.technova.example',
            career_email='jobs@technova.example',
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
        ))
        db.session.commit()
    click.echo('Testdaten angelegt.')


app.cli.add_command(seed)