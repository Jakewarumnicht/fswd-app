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

1. Datenbank zurücksetzen, leere Tabellen erstellen und anschließend Testdaten einfügen: `flask init-db`, danach `flask seed-db`
2. Echte Stellen importieren: `flask import-jobs ottonova ottonova`\
   Ausgabe z. B.: `1 Stellen von ottonova importiert.` Die Zahl kann sich ändern, weil es echte, aktuelle Stellen sind.
3. App starten: `flask run`\
   Falls Port 5000 belegt ist (auf dem Mac oft durch AirPlay): `flask run --port 5001` und in den Links unten 5000 durch 5001 ersetzen.
4. Alle Unternehmen als JSON ansehen: http://127.0.0.1:5000/api/companies\
   Dort steht ottonova mit seiner ID (nach `seed-db` ist das die 5).
5. Profilseite öffnen: http://127.0.0.1:5000/companies/5\
   Zu sehen sind Fakten, die offene Werkstudentenstelle mit Link zur Bewerbung und der Kontakt.
6. Stellen filtern. Es erscheinen nur Stellen mit diesem Standort bzw. Arbeitsmodell:
   - http://127.0.0.1:5000/api/jobs?location=München
   - http://127.0.0.1:5000/api/jobs?work_model=Hybrid
7. Fehlerfall: http://127.0.0.1:5000/api/companies/99 liefert `{"error": "Nicht gefunden"}`.
8. Den Import aus Schritt 2 noch einmal ausführen, in einem zweiten Terminal (dort vorher `source venv/bin/activate`): Die Stellen sind danach nicht doppelt da.

### Nachweise

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Datenmodell angepasst (Beziehungen und Spaltennamen korrigiert) | [addec04](https://github.com/Jakewarumnicht/fswd-app/commit/addec04), [16607fe](https://github.com/Jakewarumnicht/fswd-app/commit/16607fe), [9b3cc0d](https://github.com/Jakewarumnicht/fswd-app/commit/9b3cc0d), [27cd100](https://github.com/Jakewarumnicht/fswd-app/commit/27cd100) |  |
| Befehl `flask seed-db` mit Testdaten angelegt: 4 Beispiel-Unternehmen, Werkstudentenstellen und Skills | [e0ca9ca](https://github.com/Jakewarumnicht/fswd-app/commit/e0ca9ca), [e2df2d4](https://github.com/Jakewarumnicht/fswd-app/commit/e2df2d4), [7fec697](https://github.com/Jakewarumnicht/fswd-app/commit/7fec697), [405b557](https://github.com/Jakewarumnicht/fswd-app/commit/405b557), [6176158](https://github.com/Jakewarumnicht/fswd-app/commit/6176158), [aad22a5](https://github.com/Jakewarumnicht/fswd-app/commit/aad22a5), [4ebb3d1](https://github.com/Jakewarumnicht/fswd-app/commit/4ebb3d1), [6499439](https://github.com/Jakewarumnicht/fswd-app/commit/6499439), [a103f79](https://github.com/Jakewarumnicht/fswd-app/commit/a103f79), [e9f2baf](https://github.com/Jakewarumnicht/fswd-app/commit/e9f2baf), [7bd11d2](https://github.com/Jakewarumnicht/fswd-app/commit/7bd11d2), [f2fb9cb](https://github.com/Jakewarumnicht/fswd-app/commit/f2fb9cb), [b11e38b](https://github.com/Jakewarumnicht/fswd-app/commit/b11e38b), [6e1c840](https://github.com/Jakewarumnicht/fswd-app/commit/6e1c840) |  |
| Profilseite für Unternehmen gebaut: Blueprint, Template mit Fakten, Schlagwörtern, Stellen und Kontakt | [27d9334](https://github.com/Jakewarumnicht/fswd-app/commit/27d9334), [d1456a2](https://github.com/Jakewarumnicht/fswd-app/commit/d1456a2), [1b40ab3](https://github.com/Jakewarumnicht/fswd-app/commit/1b40ab3), [6bc75a3](https://github.com/Jakewarumnicht/fswd-app/commit/6bc75a3), [1cb425d](https://github.com/Jakewarumnicht/fswd-app/commit/1cb425d), [59493e8](https://github.com/Jakewarumnicht/fswd-app/commit/59493e8), [fcfaff3](https://github.com/Jakewarumnicht/fswd-app/commit/fcfaff3), [049c267](https://github.com/Jakewarumnicht/fswd-app/commit/049c267), [51ce088](https://github.com/Jakewarumnicht/fswd-app/commit/51ce088), [11210cd](https://github.com/Jakewarumnicht/fswd-app/commit/11210cd) |  |
| REST-API gebaut: `to_dict` für Unternehmen und Stellen, `GET /api/companies`, `GET /api/companies/<id>`, `GET /api/jobs` und Fehler 404 als JSON | [74c5798](https://github.com/Jakewarumnicht/fswd-app/commit/74c5798), [d2844ed](https://github.com/Jakewarumnicht/fswd-app/commit/d2844ed), [8a673b1](https://github.com/Jakewarumnicht/fswd-app/commit/8a673b1), [6f9d85e](https://github.com/Jakewarumnicht/fswd-app/commit/6f9d85e), [57a1e60](https://github.com/Jakewarumnicht/fswd-app/commit/57a1e60), [0bc2bda](https://github.com/Jakewarumnicht/fswd-app/commit/0bc2bda) |  |
| Filter für die Stellen-API: nach Arbeitsmodell (`?work_model=`) und nach Standort des Unternehmens mit Join (`?location=`) | [16ef2b4](https://github.com/Jakewarumnicht/fswd-app/commit/16ef2b4), [cd29c19](https://github.com/Jakewarumnicht/fswd-app/commit/cd29c19) |  |
| Import echter Werkstudentenstellen aus dem Personio-XML-Feed: Bibliothek `requests`, Befehl `flask import-jobs`, kein doppelter Import, Zeitpunkt der letzten Aktualisierung | [26c0937](https://github.com/Jakewarumnicht/fswd-app/commit/26c0937), [7ba17c0](https://github.com/Jakewarumnicht/fswd-app/commit/7ba17c0), [18324f2](https://github.com/Jakewarumnicht/fswd-app/commit/18324f2), [5852e5c](https://github.com/Jakewarumnicht/fswd-app/commit/5852e5c), [9dcee4f](https://github.com/Jakewarumnicht/fswd-app/commit/9dcee4f) |  |
| Schlagwörter automatisch aus den Stellentexten erkennen und bei Stelle und Unternehmen speichern, als Grundlage für das Matching | [45c15c4](https://github.com/Jakewarumnicht/fswd-app/commit/45c15c4), [ca8981c](https://github.com/Jakewarumnicht/fswd-app/commit/ca8981c), [b0fb460](https://github.com/Jakewarumnicht/fswd-app/commit/b0fb460) |  |

---

## Portfolio Ownership

I owned Portfolio **B** in our **4-person** team.

| Portfolio Task | Proof |
| :-- | :-- |
| **App Scope** | |
| Synthesize discovery findings | |
| Maintain the value proposition | [7bd11d2](https://github.com/Jakewarumnicht/fswd-app/commit/7bd11d2): Testfirma bewusst ohne Stelle, da laut Value Proposition auch Firmen ohne Stelle angezeigt werden |
| | [ca8981c](https://github.com/Jakewarumnicht/fswd-app/commit/ca8981c): Schlagwörter werden automatisch aus dem Stellentext ermittelt, wie in der Value Proposition beschrieben |
| Control project scope | [DD01](../design-decision/01-datenquelle-stellen.md): automatischer Import statt Firmenkonto, passend zur Value Proposition |
| Maintain feedback response | |
| **Data Integration** | |
| Integrate the data model | [addec04](https://github.com/Jakewarumnicht/fswd-app/commit/addec04), [16607fe](https://github.com/Jakewarumnicht/fswd-app/commit/16607fe), [27cd100](https://github.com/Jakewarumnicht/fswd-app/commit/27cd100): Beziehungen und Spaltennamen in db.py korrigiert |
| Coordinate data constraints | |
| Review schema changes | [DD02](../design-decision/02-erneuter-import.md): Datenmodell geprüft, Merkliste speichert Firmen und keine Stellen |
| Verify database readiness | [da620b7](https://github.com/Jakewarumnicht/fswd-app/commit/da620b7): flask init-db im Walkthrough ergänzt |
| | *13.12.:* Walkthrough mit init-db, seed-db und Import komplett getestet |
| | [0916d3e](https://github.com/Jakewarumnicht/fswd-app/commit/0916d3e): SQLite-Datei ins Repository, .gitignore angepasst |

---

## Design Decisions that I led

- [01: Woher kommen die Stellen?](../design-decision/01-datenquelle-stellen.md)
- [02: Was passiert beim erneuten Import?](../design-decision/02-erneuter-import.md)

---

## AI Directory

[You must maintain a comprehensive AI Directory, as per [FB1 Regulations on Generative AI Use](../assets/pdf/FB1_KI_Regelung_DE_ENG.pdf). "Catch-all" disclosure (like "AI Tool used for bugfixing") is generally not sufficient. You may list an *AI Tool* multiple times, e.g., if you have used it for different purposes / in different parts of your project. Any use of Agentic AI is **strictly prohibited**.]

| #   | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :--     | :--            | :--                             | :--                         |
| 01  |         |                |                                 |                             |
| 02  |         |                |                                 |                             |
| ... |         |                |                                 |                             |
