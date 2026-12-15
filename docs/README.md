# Uni2Work

Uni2Work ist eine Plattform, die Studierende und Unternehmen für Werkstudentenstellen zusammenbringt.

Studierende können passende Unternehmen und Stellen finden, während Unternehmen Studierende anhand relevanter Fähigkeiten und Interessen erreichen können. Die Plattform unterstützt dabei unter anderem Matching, Unternehmensprofile und eine persönliche Merkliste für interessante Stellen.

---

## Documentation Contents

- [Value Proposition](01-value-proposition.md)
- [Data Model](02-data-model.md)
- [Design Decisions](design-decision/)
- [Product Discovery](product-discovery/)
- [Contributors](contributors/)

---

## Installation

Zuerst müssen die benötigten Python-Pakete installiert werden:

```bash
python3 -m pip install -r requirements.txt
```

## Database Setup

Die Datenbank wird mit folgenden Befehlen vorbereitet:

```bash
flask init-db
flask seed-db
```

`flask init-db` erstellt die Datenbanktabellen neu. Dabei werden bereits vorhandene Daten gelöscht.

`flask seed-db` fügt Testdaten wie Skills und Beispielunternehmen hinzu.

Die Befehle sollten in dieser Reihenfolge ausgeführt werden.

---

## Start Application

Die Anwendung kann anschließend gestartet werden:

```bash
flask run
```

Danach ist sie standardmäßig erreichbar unter:

```text
http://127.0.0.1:5000
```

Falls Port 5000 bereits verwendet wird:

```bash
flask run --port 5001
```

---

## Import Real Job Postings

Werkstudentenstellen können über Personio importiert werden:

```bash
flask import-jobs SLUG NAME
```

Beispiel:

```bash
flask import-jobs ottonova ottonova
```

Der Import kann mehrfach ausgeführt werden. Bereits vorhandene Stellen werden dabei aktualisiert und nicht doppelt angelegt.

---

## REST API

Nach dem Start der Anwendung stehen unter anderem folgende JSON-Endpunkte zur Verfügung:

```text
/api/companies
/api/companies/5
/api/jobs
/api/jobs?work_model=Hybrid
/api/jobs?location=Berlin
```

Bei einer nicht vorhandenen Company-ID, zum Beispiel:

```text
/api/companies/99
```

wird eine JSON-Fehlermeldung mit Statuscode 404 zurückgegeben.

---

## Bookmark Feature

Studierende können interessante Stellen in ihrer persönlichen Merkliste speichern.

Für gespeicherte Stellen können außerdem ein Bewerbungsstatus und eine eigene Notiz hinterlegt werden.

Verfügbare Statuswerte sind:

- gemerkt
- beworben
- interview
- abgelehnt

---

## Refinements since Submission

Dieser Abschnitt wird nach der mündlichen Prüfung ergänzt, falls dort weitere Anpassungen oder Verbesserungen vereinbart werden.