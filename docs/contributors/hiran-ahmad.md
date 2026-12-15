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

Vorher: Die App wie in der README beschrieben installieren, in den Projektordner wechseln und die virtuelle Umgebung starten (`source venv/bin/activate`).

1. Datenbank zurücksetzen, leere Tabellen erstellen und anschließend Testdaten einfügen:

   ```bash
   flask init-db
   flask seed-db
   ```

   Achtung: Dabei werden die bisherigen Daten in der lokalen Datenbank zurückgesetzt.

2. Echte Werkstudentenstellen von 1KOMMA5° importieren:

   ```bash
   flask import-jobs 1komma5grad "1KOMMA5°"
   ```

   Ausgabe z. B.: `20 Stellen von 1KOMMA5° importiert.`

   Die Anzahl kann sich ändern, da es sich um echte, aktuelle Stellenangebote handelt.

3. App starten:

   ```bash
   flask run
   ```

   Falls Port 5000 belegt ist (auf dem Mac beispielsweise durch AirPlay):

   ```bash
   flask run --port 5001
   ```

   In diesem Fall in den folgenden Links 5000 durch 5001 ersetzen.

4. Login-Seite öffnen:

   http://127.0.0.1:5000/login

   Mit dem Testkonto anmelden:

   - E-Mail: `student@test.de`
   - Passwort: `student123`

5. Alle Unternehmen als JSON ansehen:

   http://127.0.0.1:5000/api/companies

   Dort steht nach dem Import 1KOMMA5° mit der erwarteten ID 5.

6. Unternehmensprofil öffnen:

   http://127.0.0.1:5000/companies/5

   Alternativ über die Navigation auf „Entdecken“ gehen und bei einem Unternehmen auf „Unternehmensprofil →“ klicken.

   Zu sehen sind die Fakten zum Unternehmen, die Schlagwörter, die offenen Werkstudentenstellen mit Bewerbungslinks sowie die Kontaktdaten.

   Fehlende Informationen werden als „keine Angabe“ dargestellt.

   Um den Fall eines Unternehmens ohne offene Werkstudentenstellen zu überprüfen, die ID der Testfirma Kreativhafen unter http://127.0.0.1:5000/api/companies nachsehen und deren Unternehmensprofil unter `/companies/<id>` öffnen.

   Dort erscheint der Hinweis „Aktuell keine Werkstudentenstelle ausgeschrieben“.

7. Stellen über die REST-API filtern:

   - Nach Standort:
     http://127.0.0.1:5000/api/jobs?location=Hamburg

   - Nach Arbeitsmodell:
     Unter http://127.0.0.1:5000/api/jobs ein vorhandenes Arbeitsmodell auswählen und als Filter verwenden, beispielsweise:
     http://127.0.0.1:5000/api/jobs?work_model=Hybrid

   Es werden nur Stellen angezeigt, die dem jeweiligen Filter entsprechen.

8. Fehlerfall überprüfen:

   http://127.0.0.1:5000/api/companies/99

   Für ein nicht vorhandenes Unternehmen wird der HTTP-Statuscode 404 mit folgender JSON-Antwort zurückgegeben:

   ```json
   {"error": "Nicht gefunden"}
   ```

9. Erneuten Import überprüfen:

   Zuerst die vorhandenen Stellen-IDs unter http://127.0.0.1:5000/api/jobs ansehen.

   Anschließend ein zweites Terminal öffnen und zuerst in den Projektordner wechseln. Dort die virtuelle Umgebung aktivieren und den Import erneut ausführen:

   ```bash
   source venv/bin/activate
   flask import-jobs 1komma5grad "1KOMMA5°"
   ```

   Danach die Stellen-API erneut aufrufen.

   Bereits vorhandene Stellen werden aktualisiert, statt gelöscht und neu angelegt zu werden. Die Stellen sind nicht doppelt vorhanden und die IDs weiterhin angebotener Stellen bleiben gleich.

   Dadurch bleiben die Verknüpfungen zu gemerkten Stellen erhalten.

   Diese Importstrategie ist in [DD02](../design-decision/02-erneuter-import.md) dokumentiert.

### Nachweise

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Datenmodell angepasst (Beziehungen und Spaltennamen korrigiert) | [addec04](https://github.com/Jakewarumnicht/fswd-app/commit/addec04), [16607fe](https://github.com/Jakewarumnicht/fswd-app/commit/16607fe), [9b3cc0d](https://github.com/Jakewarumnicht/fswd-app/commit/9b3cc0d), [27cd100](https://github.com/Jakewarumnicht/fswd-app/commit/27cd100) | [AI Directory](#ai-directory), #02 |
| Befehl `flask seed-db` mit Testdaten angelegt: 4 Beispiel-Unternehmen, Werkstudentenstellen und Skills | [e0ca9ca](https://github.com/Jakewarumnicht/fswd-app/commit/e0ca9ca), [e2df2d4](https://github.com/Jakewarumnicht/fswd-app/commit/e2df2d4), [7fec697](https://github.com/Jakewarumnicht/fswd-app/commit/7fec697), [405b557](https://github.com/Jakewarumnicht/fswd-app/commit/405b557), [6176158](https://github.com/Jakewarumnicht/fswd-app/commit/6176158), [aad22a5](https://github.com/Jakewarumnicht/fswd-app/commit/aad22a5), [4ebb3d1](https://github.com/Jakewarumnicht/fswd-app/commit/4ebb3d1), [6499439](https://github.com/Jakewarumnicht/fswd-app/commit/6499439), [a103f79](https://github.com/Jakewarumnicht/fswd-app/commit/a103f79), [e9f2baf](https://github.com/Jakewarumnicht/fswd-app/commit/e9f2baf), [7bd11d2](https://github.com/Jakewarumnicht/fswd-app/commit/7bd11d2), [f2fb9cb](https://github.com/Jakewarumnicht/fswd-app/commit/f2fb9cb), [b11e38b](https://github.com/Jakewarumnicht/fswd-app/commit/b11e38b), [6e1c840](https://github.com/Jakewarumnicht/fswd-app/commit/6e1c840) | [AI Directory](#ai-directory), #03 und #04 |
| Profilseite für Unternehmen gebaut: Blueprint, Template mit Fakten, Schlagwörtern, Stellen und Kontakt | [27d9334](https://github.com/Jakewarumnicht/fswd-app/commit/27d9334), [d1456a2](https://github.com/Jakewarumnicht/fswd-app/commit/d1456a2), [1b40ab3](https://github.com/Jakewarumnicht/fswd-app/commit/1b40ab3), [6bc75a3](https://github.com/Jakewarumnicht/fswd-app/commit/6bc75a3), [1cb425d](https://github.com/Jakewarumnicht/fswd-app/commit/1cb425d), [59493e8](https://github.com/Jakewarumnicht/fswd-app/commit/59493e8), [fcfaff3](https://github.com/Jakewarumnicht/fswd-app/commit/fcfaff3), [049c267](https://github.com/Jakewarumnicht/fswd-app/commit/049c267), [51ce088](https://github.com/Jakewarumnicht/fswd-app/commit/51ce088), [11210cd](https://github.com/Jakewarumnicht/fswd-app/commit/11210cd) | [AI Directory](#ai-directory), #05 |
| REST-API gebaut: `to_dict` für Unternehmen und Stellen, `GET /api/companies`, `GET /api/companies/<id>`, `GET /api/jobs` und Fehler 404 als JSON | [74c5798](https://github.com/Jakewarumnicht/fswd-app/commit/74c5798), [d2844ed](https://github.com/Jakewarumnicht/fswd-app/commit/d2844ed), [8a673b1](https://github.com/Jakewarumnicht/fswd-app/commit/8a673b1), [6f9d85e](https://github.com/Jakewarumnicht/fswd-app/commit/6f9d85e), [57a1e60](https://github.com/Jakewarumnicht/fswd-app/commit/57a1e60), [0bc2bda](https://github.com/Jakewarumnicht/fswd-app/commit/0bc2bda) | [AI Directory](#ai-directory), #06 |
| Filter für die Stellen-API: nach Arbeitsmodell (`?work_model=`) und nach Standort des Unternehmens mit Join (`?location=`) | [16ef2b4](https://github.com/Jakewarumnicht/fswd-app/commit/16ef2b4), [cd29c19](https://github.com/Jakewarumnicht/fswd-app/commit/cd29c19) | [AI Directory](#ai-directory), #06 |
| Import echter Werkstudentenstellen aus dem Personio-XML-Feed: Bibliothek `requests`, Befehl `flask import-jobs`, kein doppelter Import, Zeitpunkt der letzten Aktualisierung | [26c0937](https://github.com/Jakewarumnicht/fswd-app/commit/26c0937), [7ba17c0](https://github.com/Jakewarumnicht/fswd-app/commit/7ba17c0), [18324f2](https://github.com/Jakewarumnicht/fswd-app/commit/18324f2), [5852e5c](https://github.com/Jakewarumnicht/fswd-app/commit/5852e5c), [9dcee4f](https://github.com/Jakewarumnicht/fswd-app/commit/9dcee4f) | Personio-XML-Feed; [AI Directory](#ai-directory), #07 |
| Schlagwörter automatisch aus den Stellentexten erkennen und bei Stelle und Unternehmen speichern, als Grundlage für das Matching | [45c15c4](https://github.com/Jakewarumnicht/fswd-app/commit/45c15c4), [ca8981c](https://github.com/Jakewarumnicht/fswd-app/commit/ca8981c), [b0fb460](https://github.com/Jakewarumnicht/fswd-app/commit/b0fb460) | [AI Directory](#ai-directory), #08 |
| Importstrategie nach Absprache mit Sibel auf Aktualisieren umgestellt, damit die IDs bestehender Stellen erhalten bleiben und gemerkte Stellen weiterhin in der Merkliste verfügbar sind, sofern diese Stellen noch angeboten werden | [fe34294](https://github.com/Jakewarumnicht/fswd-app/commit/fe34294), [f953d4d](https://github.com/Jakewarumnicht/fswd-app/commit/f953d4d), [PR #10](https://github.com/Jakewarumnicht/fswd-app/pull/10) | [DD02](../design-decision/02-erneuter-import.md), Absprache mit Sibel vom 15.12.; AI Directory #21 (zu prüfen) |
| Skill-Liste in `seed.py` von 5 auf 47 Einträge und Studiengang-Liste von 4 auf 41 Einträge erweitert, um die Datengrundlage für das Matching zu verbessern | [dc0a400](https://github.com/Jakewarumnicht/fswd-app/commit/dc0a400), [0ab1fba](https://github.com/Jakewarumnicht/fswd-app/commit/0ab1fba) | AI Directory #22 und #23 (zu prüfen) |
| Firmenseite entsprechend dem gemeinsamen UI-Entwurf gestaltet: `components.css` erstellt, Schlagwort-Pillen und Match-Pille gestaltet sowie die Firmenseite auf gemeinsame CSS-Klassen umgestellt | [PR #6](https://github.com/Jakewarumnicht/fswd-app/pull/6), [PR #9](https://github.com/Jakewarumnicht/fswd-app/pull/9) | Gemeinsamer UI-Entwurf, CSS-Plan von Jonas |
| SQLite-Datei in das Repository aufgenommen, `.gitignore` angepasst und nach dem Merge die finale Datenbank mit 5 Firmen, 23 Stellen, 47 Skills und 41 Studiengängen neu erzeugt und getestet | [0916d3e](https://github.com/Jakewarumnicht/fswd-app/commit/0916d3e), [049ba2e](https://github.com/Jakewarumnicht/fswd-app/commit/049ba2e), [PR #14](https://github.com/Jakewarumnicht/fswd-app/pull/14) | AI Directory #14 und #26 (zu prüfen) |

---

## Portfolio Ownership

I owned Portfolio **B** in our **4-person** team.

| Portfolio Task | Proof |
| :-- | :-- |
| **App Scope** | |
| Synthesize discovery findings | |
| Maintain the value proposition | [7bd11d2](https://github.com/Jakewarumnicht/fswd-app/commit/7bd11d2): Testfirma bewusst ohne Stelle, da laut Value Proposition auch Firmen ohne Stelle angezeigt werden |
| | [ca8981c](https://github.com/Jakewarumnicht/fswd-app/commit/ca8981c): Schlagwörter werden automatisch aus dem Stellentext ermittelt, wie in der Value Proposition beschrieben |
| Control project scope | [DD01](../design-decision/01-datenquelle-stellen.md): Automatischer Import statt Firmenkonto, passend zur Value Proposition |
| Maintain feedback response | [PR #6](https://github.com/Jakewarumnicht/fswd-app/pull/6): Auf Grundlage von Jonas' CSS-Plan und unserem gemeinsamen UI-Entwurf habe ich die Datei `components.css` erstellt und Stile für Schlagwort-Pillen, die Match-Pille und die Firmenseite umgesetzt. |
| | [PR #8](https://github.com/Jakewarumnicht/fswd-app/pull/8): Entsprechend der neuen Aufgabenverteilung im Team vom 15.12. habe ich die Sidebar gestaltet und an unseren gemeinsamen UI-Entwurf angepasst. |
| | [PR #9](https://github.com/Jakewarumnicht/fswd-app/pull/9): Die Firmenseite habe ich auf die gemeinsamen CSS-Klassen umgestellt, damit die Gestaltung innerhalb der Anwendung einheitlich ist. |
| **Data Integration** | |
| Integrate the data model | [addec04](https://github.com/Jakewarumnicht/fswd-app/commit/addec04), [16607fe](https://github.com/Jakewarumnicht/fswd-app/commit/16607fe), [27cd100](https://github.com/Jakewarumnicht/fswd-app/commit/27cd100): Beziehungen und Spaltennamen in `db.py` korrigiert |
| | [dc0a400](https://github.com/Jakewarumnicht/fswd-app/commit/dc0a400), [0ab1fba](https://github.com/Jakewarumnicht/fswd-app/commit/0ab1fba): Skill-Liste von 5 auf 47 Einträge und Studiengang-Liste von 4 auf 41 Einträge erweitert. |
| Coordinate data constraints | [PR #10](https://github.com/Jakewarumnicht/fswd-app/pull/10): Nach der Absprache mit Sibel am 15.12. habe ich die Importstrategie auf Aktualisieren umgestellt, da ihre Merkliste die `job_id` einzelner Stellen speichert. Dadurch bleiben gemerkte Stellen auch nach einem erneuten Import erhalten, sofern sie weiterhin vorhanden sind. |
| Review schema changes | [DD02](../design-decision/02-erneuter-import.md): Datenmodell geprüft und festgestellt, dass die Merkliste inzwischen einzelne Stellen über die `job_id` speichert. Daraufhin habe ich DD02 am 15.12. überarbeitet. |
| Verify database readiness | [da620b7](https://github.com/Jakewarumnicht/fswd-app/commit/da620b7): `flask init-db` im Walkthrough ergänzt |
| | *13.12.:* Walkthrough mit `init-db`, `seed-db` und Import komplett getestet |
| | [0916d3e](https://github.com/Jakewarumnicht/fswd-app/commit/0916d3e): SQLite-Datei ins Repository aufgenommen und `.gitignore` angepasst |
| | *15.12.:* Nach dem Merge von Jonas' Branch habe ich `init-db`, `seed-db` und den Stellenimport mit der neuen `db.py` getestet. Dashboard, Entdecken, Merkliste, Profil und die Firmenseiten luden ohne Fehler. |
| | [PR #14](https://github.com/Jakewarumnicht/fswd-app/pull/14): Finale SQLite-Datenbank neu erzeugt und getestet. Sie enthält 5 Firmen, 23 Stellen, 47 Skills und 41 Studiengänge. |

---

## Design Decisions that I led

- [01: Woher kommen die Stellen?](../design-decision/01-datenquelle-stellen.md)
- [02: Was passiert beim erneuten Import?](../design-decision/02-erneuter-import.md)

---

## AI Directory

| # | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :-- | :-- | :-- | :-- |
| 01 | [ChatGPT](https://chatgpt.com/) (zu prüfen) | Verständnis der Einrichtung der lokalen Entwicklungsumgebung | GitHub, Repository, Git-Branches, `.venv` | 10.12.2026: Erklärung des Klonens des Repositorys auf macOS, der Erstellung eines eigenen Branches, der GitHub-Anbindung und der Einrichtung einer virtuellen Python-Umgebung. Rekonstruierter Prompt: „Wie richte ich das GitHub-Projekt lokal auf meinem Mac ein?“ |
| 02 | [Claude](https://claude.ai/) (zu prüfen) | Analyse und Verständnis von Fehlern im Datenmodell | `db.py` | 10.12.2026: Erklärung der fehlerhaft benannten Beziehungen zwischen Company und Skill sowie der unterschiedlichen Schreibweise von `min_Semester` und `min_semester`. Rekonstruierter Prompt: „Warum funktionieren diese Datenbankbeziehungen nicht und welche Auswirkungen hat die unterschiedliche Schreibweise?“ |
| 03 | [ChatGPT](https://chatgpt.com/) (zu prüfen) | Verständnis des Seed-Vorgangs und der Erstellung von Testdaten | `seed.py`, `seed-db` | 11.–12.12.2026: Erklärung der Funktionsweise des Seed-Befehls und des Befüllens der Datenbank mit fiktiven Testfirmen. Rekonstruierter Prompt: „Wie funktioniert der seed-db-Befehl und wie kann ich damit Testdaten anlegen?“ |
| 04 | [Claude](https://claude.ai/) (zu prüfen) | Verständnis der Zuordnung von Skills | `seed.py` | 11.–12.12.2026: Erklärung der Beziehungen zwischen Firmen, Werkstudentenstellen und Skills wie Python und SQL als Grundlage für das Matching. Rekonstruierter Prompt: „Wie werden Skills den Firmen und Stellenangeboten im bestehenden Datenmodell zugeordnet?“ |
| 05 | [Claude](https://claude.ai/) (zu prüfen) | Verständnis der technischen Konzepte für die Firmenprofil-Seite | `company.py`, `company_detail.html`, `base.html` | 12.–13.12.2026: Erklärung von Flask-Blueprints, der Route `/companies/<id>`, Jinja-Template-Blöcken, der Darstellung von Firmeninformationen, Schlagwörtern, Bewerbungslinks und Kontaktdaten sowie der bedingten Anzeige fehlender Angaben. Rekonstruierter Prompt: „Wie funktioniert die Darstellung eines Firmenprofils und wie kann ich fehlende Angaben sinnvoll behandeln?“ |
| 06 | [Claude](https://claude.ai/) (zu prüfen) | Verständnis von REST-Endpunkten und JSON-Ausgaben | `api.py`, `db.py` | 13.12.2026: Erklärung der `to_dict()`-Methoden für Company und JobPosting, der Endpunkte `GET /api/companies`, `GET /api/companies/<id>` und `GET /api/jobs`, der JSON-Fehlermeldungen bei Statuscode 404 und der Filterung nach Arbeitsmodell und Ort. Rekonstruierter Prompt: „Wie funktionieren diese API-Endpunkte und die Umwandlung von Datenbankobjekten in JSON?“ |
| 07 | [Claude](https://claude.ai/) (zu prüfen) | Verständnis des Imports externer Stellenangebote | `importer.py`, `requirements.txt` | 13.12.2026: Erklärung der Bibliothek `requests`, des Abrufens von Personio-Stellenangeboten, des Befehls `flask import-jobs`, der Vermeidung doppelter Einträge und der Bedeutung von `last_synced_at`. Rekonstruierter Prompt: „Wie funktioniert der Import von Personio-Stellenangeboten und wie können doppelte Einträge vermieden werden?“ |
| 08 | [Claude](https://claude.ai/) (zu prüfen) | Verständnis der automatischen Schlagwort-Zuordnung | `importer.py` | 13.12.2026: Diskussion von Möglichkeiten zur Erkennung bekannter Skills in Stellenbeschreibungen und ihrer Zuordnung zur jeweiligen Stelle und Firma. Rekonstruierter Prompt: „Wie kann ich Stellenbeschreibungen nach vorhandenen Skills durchsuchen und die gefundenen Skills zuordnen?“ |
| 09 | [ChatGPT](https://chatgpt.com/) (zu prüfen) | Diskussion alternativer Datenquellen für Stellenangebote | `01-datenquelle-stellen.md`, Branch `dd-01-greenhouse` | 13.12.2026: Vergleich der Vor- und Nachteile von Personio, Greenhouse und der manuellen Eingabe von Stellenangeboten. Bezug zur Greenhouse-Alternative und zur Messung mit curl. Rekonstruierter Prompt: „Welche Vor- und Nachteile haben Personio, Greenhouse und die manuelle Eingabe als Datenquellen?“ |
| 10 | [ChatGPT](https://chatgpt.com/) (zu prüfen) | Diskussion alternativer Strategien für den erneuten Import | `02-erneuter-import.md`, Branch `dd-02-aktualisieren` | 13.12.2026: Diskussion der Unterschiede zwischen dem Löschen und erneuten Anlegen von Stellenangeboten und der Aktualisierung vorhandener Datenbankeinträge. Bezug zum Vergleich der Stellen-IDs. Rekonstruierter Prompt: „Welche Vor- und Nachteile haben das Ersetzen und das Aktualisieren bestehender Stellenangebote?“ |
| 11 | [ChatGPT](https://chatgpt.com/) (zu prüfen) | Beratung zur Strukturierung der Contributor-Dokumentation | Contributor-Seite, Design-Decision-Verlinkungen, Walkthrough | Beratung zur übersichtlichen Darstellung der eigenen Projektbeiträge und zum Aufbau einer nachvollziehbaren Schritt-für-Schritt-Anleitung. Rekonstruierter Prompt: „Wie kann ich meine Projektbeiträge und die Schritte zum Ausprobieren meiner Funktionen verständlich dokumentieren?“ |
| 12 | [ChatGPT](https://chatgpt.com/) (zu prüfen) | Beratung zur Strukturierung der Installationsanleitung | `README.md`, Abschnitt Sibel | Beratung zur verständlichen Dokumentation der Befehle zur Datenbankinitialisierung, zum Einfügen von Testdaten und zum Stellenimport. Rekonstruierter Prompt: „Wie kann ich die benötigten Schritte und Befehle im README verständlich beschreiben?“ |
| 13 | [Claude](https://claude.ai/) (zu prüfen) | Verständnis von Merge-Konflikten | Git-Branches, konfliktbetroffene Dateien | Erklärung der Ursachen von Konflikten beim Zusammenführen verschiedener Entwicklungsbranches und möglicher manueller Lösungswege. Rekonstruierter Prompt: „Wie entstehen Merge-Konflikte und wie kann ich diese nachvollziehen und lösen?“ |
| 14 | [Claude](https://claude.ai/) (zu prüfen) | Verständnis von Datenbankproblemen und Testergebnissen | SQLite-Datenbank, Tests, Portfolio-Dokumentation | Erklärung möglicher Datenbankprobleme nach dem Merge und Unterstützung bei der Interpretation von Testergebnissen. Rekonstruierter Prompt: „Warum treten nach dem Merge Probleme mit der SQLite-Datenbank auf und wie kann ich die Funktionen überprüfen?“ |
| 15 | [ChatGPT](https://chatgpt.com/) | Sprachliche Überarbeitung der Design Decision 01 | `01-datenquelle-stellen.md` | Sprachliche Überarbeitung des selbst verfassten Vergleichs der verschiedenen Datenquellen. Rekonstruierter Prompt: „Formuliere meinen Text verständlicher, ohne den fachlichen Inhalt zu verändern.“ |
| 16 | [ChatGPT](https://chatgpt.com/) | Sprachliche Überarbeitung der Design Decision 02 | `02-erneuter-import.md` | Sprachliche Überarbeitung der eigenen Beschreibung der Importstrategien hinsichtlich Verständlichkeit, Rechtschreibung und Satzbau. Rekonstruierter Prompt: „Überarbeite meinen Text sprachlich, ohne die technischen Aussagen zu verändern.“ |
| 17 | [ChatGPT](https://chatgpt.com/) | Sprachliche Überarbeitung der Contributor-Seite | Contributor-Seite, Walkthrough | Sprachliche Verbesserung der selbst verfassten Beschreibungen der Projektbeiträge und der Schritt-für-Schritt-Anleitung. Rekonstruierter Prompt: „Formuliere meine Beschreibungen verständlicher, ohne neue Inhalte hinzuzufügen.“ |
| 18 | [ChatGPT](https://chatgpt.com/) | Sprachliche Überarbeitung des README-Abschnitts | `README.md`, Abschnitt Sibel | Sprachliche Überarbeitung der selbst verfassten Anleitung zur Datenbankinitialisierung, zum Einfügen von Testdaten und zum Stellenimport. Rekonstruierter Prompt: „Verbessere die Rechtschreibung und den Satzbau meiner Anleitung, ohne den Inhalt oder die Befehle zu verändern.“ |
| 19 | [ChatGPT](https://chatgpt.com/) | Sprachliche Formulierung der Feature-Pull-Request-Beschreibung | PR #3, `feature/company-api` → `main` | Eigene Angaben zu den implementierten Funktionen, Testmöglichkeiten und Hinweisen bereitgestellt. ChatGPT formulierte daraus die Beschreibung, die anschließend eigenständig geprüft und eingefügt wurde. Rekonstruierter Prompt: „Formuliere aus meinen Angaben eine verständliche Pull-Request-Beschreibung, ohne den Inhalt zu verändern.“ |
| 20 | [ChatGPT](https://chatgpt.com/) | Sprachliche Formulierung der SQLite-Pull-Request-Beschreibung | PR „SQLite-Datenbank hinzufügen und .gitignore anpassen“, `feature/sqlite-datei` → `main` | Eigene Angaben zu den vorgenommenen Änderungen bereitgestellt. ChatGPT formulierte daraus die Beschreibung, die anschließend eigenständig geprüft, gekürzt und eingefügt wurde. Rekonstruierter Prompt: „Formuliere anhand meiner Angaben eine verständliche Beschreibung für den Pull Request.“ |
| 21 | [Claude](https://claude.ai/) (zu prüfen) | Verständnis der Umstellung der Importstrategie | `importer.py`, `02-erneuter-import.md`, PR #10 | 15.12.2026: Diskussion der Aktualisierung bestehender Stellenangebote anstelle des Löschens und erneuten Anlegens. Rekonstruierter Prompt: „Wie können bestehende Stellenangebote beim erneuten Import aktualisiert werden, ohne ihre IDs zu verändern?“ |
| 22 | [ChatGPT](https://chatgpt.com/) (zu prüfen) | Ideensammlung zur Erweiterung der Skill-Liste | Skill-Liste | 15.12.2026: Sammlung relevanter Skills für Werkstudentenstellen zur Erweiterung der Liste von 5 auf 47 Einträge. Rekonstruierter Prompt: „Welche weiteren Skills sind für Werkstudentenstellen relevant?“ |
| 23 | [ChatGPT](https://chatgpt.com/) (zu prüfen) | Ideensammlung zur Erweiterung der Studiengang-Liste | Studiengang-Liste | 15.12.2026: Sammlung relevanter Studiengänge zur Erweiterung der Liste von 4 auf 41 Einträge. Rekonstruierter Prompt: „Welche weiteren Studiengänge sind für unsere Matching-Anwendung sinnvoll?“ |
| 24 | [Claude](https://claude.ai/) (zu prüfen) | Verständnis des Probe-Merges und der Funktionsprüfung | Git-Branches, Anwendungsfunktionen, Tests | 15.12.2026: Erklärung möglicher Konflikte beim Zusammenführen von Entwicklungsbranches und Möglichkeiten zur anschließenden Funktionsprüfung. Rekonstruierter Prompt: „Wie kann ich einen Merge vorab prüfen und anschließend die Anwendung testen?“ |
| 25 | [Claude](https://claude.ai/) (zu prüfen) | Fehleranalyse der fehlenden Firmenanzeige | Entdecken-Seite, SQLite-Datenbank | 15.12.2026: Erklärung möglicher Ursachen für die fehlende Anzeige von Firmen auf der Entdecken-Seite. Rekonstruierter Prompt: „Warum werden auf der Entdecken-Seite keine Firmen angezeigt und welche möglichen Fehlerquellen gibt es?“ |
| 26 | [Claude](https://claude.ai/) (zu prüfen) | Verständnis der Erstellung und Überprüfung der SQLite-Datenbank | SQLite-Datenbank, `.gitignore`, PR #14 | 15.12.2026: Erklärung der Datenbankinitialisierung, der Speicherung der SQLite-Datei und möglicher Funktionsprüfungen. Rekonstruierter Prompt: „Wie kann ich überprüfen, ob die finale SQLite-Datenbank vollständig ist und korrekt funktioniert?“ |
