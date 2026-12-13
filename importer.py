import requests
import xml.etree.ElementTree as ET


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
            })
    return jobs