[← Contributors](README.md)

# Hiran Ahmad

## Meta-Goals

### Target grade

1,7

### Personal goals

Mein Ziel ist es, gemeinsam im Team unsere Projektidee technisch umzusetzen und dabei praktische Erfahrungen zu sammeln. Ich möchte den gesamten Prozess von der ersten Idee über die Planung bis hin zur fertigen Anwendung miterleben und besser verstehen, welche Schritte dafür notwenig sind. Dabei möchte ich lernen, wie man mit Herausforderungen umgeht, gemeinsam Lösungen findet und die Zusammenarbeit im Team organisiert. Am Ende möchte ich die Erfahrungen aus dem Projekt mitnehmen und ein besseres Verständnis dafür haben, wie die Entwicklung eines Softwareprojekts in der Praxis läuft.

---

## Eidesstattliche Erklärung

**[Hiran Ahmad, Matrikelnr.: 77201752269]**

Ich erkläre an Eides statt:

Diese Arbeit habe ich selbständig und eigenhändig erstellt. Die den benutzten Quellen wörtlich oder inhaltlich entnommenen Stellen habe ich als solche kenntlich gemacht. Diese Erklärung gilt für jeglichen als Projektergebnis eingereichten Inhalt, einschließlich Quellcode, Texte und Illustrationen.

KI-Systeme (z.B. LLM-basierte Werkzeuge) habe ich ausschließlich als Hilfsmittel gemäß der Vorgaben im Modul eingesetzt. Insbesondere habe ich zu keiner Zeit und in keiner Weise agentische Systeme ("Agentic AI") genutzt. Jegliche Nutzung habe ich vollständig und gemäß der geltenden Regeln und Vorgaben an HWR Berlin und Fachbereich 1 dokumentiert. 

Mir ist bewusst, dass folgendes als Täuschungsversuch gewertet wird und zu einer Beurteilung der Modulleistung mit "nicht ausreichend" führt:

- Die wörtliche oder nahezu wörtliche Wiedergabe von fremden Inhalten - einschließlich KI-generierte Inhalte - ohne Quellenangabe;
- Die nicht vollständige Offenlegung genutzter KI-Systeme;
- Jegliche Nutzung von Agentic AI.

Mir ist weiterhin bewusst, dass ich, sofern ich zur Erstellung dieser Arbeit KI-basierte Hilfsmittel verwendet habe, die Verantwortung für eventuell durch die KI generierte fehlerhafte oder verzerrte Inhalte, fehlerhafte Referenzen, Verstöße gegen das Datenschutz- und Urheberrecht oder Plagiate trage.

---

## Vertical Feature Ownership

Ich habe mich um den Bereich Unternehmen und Stellen von Uni2Work gekümmert. Ich habe, damit die App mit echten Angeboten arbeitet und nicht nur mit Testdaten, einen Import gebaut mit dem Befehl flask import-jobs. Damit werden nämlich Stellen eines Unternehmens aus seinem öffentlichen Personiokarriereportal geladen. Es werden nur Werki Stellen übernommen. Bei einem erneuten Import werden die alten Stellen ersetzt, das hat die Funktion das nichts doppelt vorkommt. Aus den Stellentexten erkennt die App automatisch Schlagwörter wie Python oder SQL und speichert sie bei der Stelle und beim Unternehmen. Das ist wichtig, weil darauf das Matching mit den Studierenden aufbaut. Jedes Unternehmen hat eine eigene Profilseite mit Fakten, Schlagwörtern, offenen Stellen mit Link zur Bewerbung und Kontaktdaten. Zusätzlich gibt es eine REST-API, die Unternehmen und Stellen als JSON ausgibt. Die Stellen lassen sich dort nach Arbeitsmodell und Standort filtern.

### Walkthrough

Vorher: Die App wie in der README beschrieben installieren und die virtuelle Umgebung starten (`source venv/bin/activate`).

1. Testdaten anlegen: `flask seed-db`
2. Echte Stellen importieren: `flask import-jobs ottonova ottonova`\
   Ausgabe z. B.: `1 Stellen von ottonova importiert.` Die Zahl kann sich ändern, weil es echte, aktuelle Stellen sind.
3. App starten: `flask run`
4. Alle Unternehmen als JSON ansehen: http://127.0.0.1:5000/api/companies\
   Dort steht ottonova mit seiner ID (nach `seed-db` ist das die 5).
5. Profilseite öffnen: http://127.0.0.1:5000/companies/5\
   Zu sehen sind Fakten, die offene Werkstudentenstelle mit Link zur Bewerbung und der Kontakt.
6. Stellen filtern. Es erscheinen nur Stellen mit diesem Standort bzw. Arbeitsmodell:
   - http://127.0.0.1:5000/api/jobs?location=München
   - http://127.0.0.1:5000/api/jobs?work_model=Hybrid
7. Fehlerfall: http://127.0.0.1:5000/api/companies/99 liefert `{"error": "Nicht gefunden"}`.
8. Den Import aus Schritt 2 noch einmal ausführen, in einem zweiten Terminal (dort vorher `source venv/bin/activate`): Die Stellen sind danach nicht doppelt da.

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| [Design Challenge research] | [Research traces](../product-discovery/01-design-challenge.md#raw-materia) | See left |
| [Refactor to use Flask Blueprints] | [d816e4](https://github.com/hwrberlin/fswd/commit/d816e4), [75a6c1](https://github.com/hwrberlin/fswd/commit/75a6c1) | [Flask Documentation](https://flask.palletsprojects.com/en/stable/blueprints/#the-concept-of-blueprints) |
|  |  |  |
|  |  |  |
|  |  |  |

---

## Portfolio Ownership

[Indicate your [Portfolio Ownership](https://hwrberlin.github.io/fswd/assessment.html#vertical-feature-and-portfolio-ownership). Usually, it will be sufficicent to just write something like: "I owned Portfolio **B** in our **4-person** team."

**In addition**, supply ample proof of ownership, primarily through work diary entries, git commit traces, and other useful artifacts. Maintain a table like this.]

| Portfolio Task | Proof |
| :-- | :-- |
| **Discovery Process** | |
| Plan discovery activities | [Discovery Plan](../product-discovery/material/02-up/.todo) |
| Maintain discovery evidence | *01.11.:* I reminded everybody to upload their discovery evidence |
| | *05.11.:* I checked all uploads for completeness |
**API** | |
| Integrate API behavior | [74a6b7](https://github.com/hwrberlin/fswd/commit/74a6b7) |
| | |
| | |

---

## Design Decisions that I led

- [00: Title](../design-decisions/dd-00.md)
- [01: How to access the database - SQL or SQLAlchemy](../design-decisions/dd-01.md)

---

## AI Directory

[You must maintain a comprehensive AI Directory, as per [FB1 Regulations on Generative AI Use](../assets/pdf/FB1_KI_Regelung_DE_ENG.pdf). "Catch-all" disclosure (like "AI Tool used for bugfixing") is generally not sufficient. You may list an *AI Tool* multiple times, e.g., if you have used it for different purposes / in different parts of your project. Any use of Agentic AI is **strictly prohibited**.]

| #   | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :--     | :--            | :--                             | :--                         |
| 01  |         |                |                                 |                             |
| 02  |         |                |                                 |                             |
| ... |         |                |                                 |                             |
