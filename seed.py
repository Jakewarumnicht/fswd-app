import click
from app import app
from db import db, Skill


@click.command('seed-db')
def seed():
    with app.app_context():
        for name in ['Python', 'Java', 'SQL', 'Marketing', 'Excel']:
            db.session.add(Skill(name=name))
        db.session.commit()
    click.echo('Testdaten angelegt.')


app.cli.add_command(seed)