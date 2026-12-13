import click
from datetime import datetime
import requests
import xml.etree.ElementTree as ET
from app import app
from db import db, Company, JobPosting, Skill


def fetch_jobs(slug):
    url = f'https://{slug}.jobs.personio.de/xml'
    response = requests.get(url, timeout=10)
    root = ET.fromstring(response.content)

    jobs = []
    for position in root.findall('position'):
        title = position.findtext('name')
        if 'werkstudent' in title.lower() or 'working student' in title.lower():
            jobs.append({
                'title': title,
                'location': position.findtext('office'),
                'apply_url': position.findtext('applyUrl'),
                'text': ' '.join(position.itertext()),
            })
    return jobs


def fetch_jobs_greenhouse(board):
    url = f'https://boards-api.greenhouse.io/v1/boards/{board}/jobs?content=true'
    response = requests.get(url, timeout=10)
    data = response.json()

    jobs = []
    for job in data['jobs']:
        title = job['title']
        if 'werkstudent' in title.lower() or 'working student' in title.lower():
            jobs.append({
                'title': title,
                'location': job['location']['name'],
                'apply_url': job['absolute_url'],
                'text': title + ' ' + job['content'],
            })
    return jobs



@click.command('import-jobs')
@click.argument('slug')
@click.argument('name')
def import_jobs(slug, name):
    with app.app_context():
        query = db.select(Company).where(Company.name == name)
        company = db.session.scalars(query).first()
        if company is None:
            company = Company(name=name, website_url=f'https://{slug}.jobs.personio.de')
            db.session.add(company)

        for old_job in company.jobs:
            db.session.delete(old_job)
        company.skills.clear()

        skills = db.session.scalars(db.select(Skill)).all()

        jobs = fetch_jobs(slug)
        for job in jobs:
            company.location = job['location']
            new_job = JobPosting(title=job['title'], apply_url=job['apply_url'])
            company.jobs.append(new_job)
            for skill in skills:
                if skill.name.lower() in job['text'].lower():
                    new_job.skills.append(skill)
                    if skill not in company.skills:
                        company.skills.append(skill)

        company.last_synced_at = datetime.now()
        db.session.commit()
    click.echo(f'{len(jobs)} Stellen von {name} importiert.')


app.cli.add_command(import_jobs)