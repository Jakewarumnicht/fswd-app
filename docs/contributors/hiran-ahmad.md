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
| Maintain feedback response | [PR #6](https://github.com/Jakewarumnicht/fswd-app/pull/6): Auf Grundlage von Jonas’ CSS-Plan und unserem gemeinsamen UI-Entwurf habe ich die Datei components.css erstellt und Stile für Schlagwort-Pillen, die Match-Pille und die Firmenseite umgesetzt. |
| | [PR #8](https://github.com/Jakewarumnicht/fswd-app/pull/8): Entsprechend der neuen Aufgabenverteilung im Team vom 15.12. habe ich die Sidebar-Stile ergänzt und die benötigten CSS-Klassen mit Jake abgestimmt. |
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

| # | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :-- | :-- | :-- | :-- |
| 01 | ChatGPT | Einrichtung der lokalen Entwicklungsumgebung | GitHub, Repository, Git-Branches, `.venv` | Erklärung der Einrichtung des Projekts auf macOS, des Klonens des Repositorys, der Erstellung eines eigenen Branches, der Verbindung mit GitHub und der Installation benötigter Python-Pakete. Sinngemäßer Prompt: „Wie klone ich das GitHub-Repository auf meinen Mac, erstelle einen eigenen Branch und richte eine virtuelle Python-Umgebung ein?“ |
| 02 | Claude | Verständnis und Analyse von Fehlern im Datenmodell | `db.py` | Erklärung fehlerhaft benannter Beziehungen zwischen Datenbankmodellen, insbesondere zwischen Firmen und Skills, sowie uneinheitlicher Spaltennamen. Sinngemäßer Prompt: „Warum funktionieren die Beziehungen zwischen den Datenbankmodellen nicht und welche Auswirkungen haben unterschiedlich benannte Spalten?“ |
| 03 | ChatGPT | Verständnis des Seed-Vorgangs und der Testdaten | `seed.py`, `seed-db` | Erklärung, wie eine Datenbank mit fiktiven Firmen befüllt werden kann, um die Anwendung unabhängig von echten Unternehmensdaten zu testen. Sinngemäßer Prompt: „Wie funktioniert der seed-db-Befehl und wozu werden Testdaten benötigt?“ |
| 04 | Claude | Zuordnung von Skills zu Firmen und Stellenangeboten | `seed.py` | Erklärung der Datenbankbeziehungen zur Zuordnung von Skills wie Python und SQL zu Testfirmen und Werkstudentenstellen als Grundlage für das Matching. Sinngemäßer Prompt: „Wie funktioniert die Zuordnung von Skills zu Firmen und Stellenangeboten im bestehenden Datenmodell?“ |
| 05 | Claude | Verständnis der Darstellung von Firmenprofilen | `company.py`, `company_detail.html`, `base.html` | Beratung zum Zusammenspiel von Flask-Routen, Datenbankabfragen und HTML-Templates bei der Darstellung von Firmeninformationen, Schlagwörtern, offenen Stellen, Bewerbungslinks und Kontaktdaten. Sinngemäßer Prompt: „Wie werden die Daten einer Firma auf der Detailseite angezeigt und wie kann ich fehlende Angaben als ‚keine Angabe‘ darstellen?“ |
| 06 | Claude | Verständnis der REST-API und ihrer Filtermöglichkeiten | `api.py`, `db.py` | Erklärung der Bereitstellung von Firmen und Stellenangeboten im JSON-Format sowie der Filterung nach Arbeitsmodell und Standort. Sinngemäßer Prompt: „Wie funktionieren REST-Endpunkte, JSON-Antworten und die Filterung von Datenbankabfragen nach Ort und Arbeitsmodell?“ |
| 07 | Claude | Verständnis des Imports externer Stellenangebote aus Personio | `importer.py`, `requirements.txt` | Erklärung des Abrufens und Verarbeitens externer Stellendaten, der benötigten Python-Bibliotheken und des Ersetzens vorhandener Stellenangebote bei einem erneuten Import. Sinngemäßer Prompt: „Wie funktioniert der Abruf von Personio-Stellenangeboten und wie können die erhaltenen Daten in der Datenbank gespeichert werden?“ |
| 08 | Claude | Verständnis der automatischen Schlagwort-Zuordnung | `importer.py` | Besprechung der Erkennung vorhandener Skills innerhalb von Stellenbeschreibungen und ihrer Zuordnung zur jeweiligen Stelle und Firma. Sinngemäßer Prompt: „Wie kann ich Stellenbeschreibungen nach bekannten Skills wie Python oder SQL durchsuchen und die gefundenen Skills zuordnen?“ |
| 09 | ChatGPT | Vergleich alternativer Datenquellen für Stellenangebote | `01-datenquelle-stellen.md` (DD01), Greenhouse-Alternativbranch | Diskussion der Vor- und Nachteile von Personio, Greenhouse und der manuellen Eingabe von Stellenangeboten. Sinngemäßer Prompt: „Welche Vor- und Nachteile haben Personio, Greenhouse und die manuelle Eingabe als Datenquellen für Werkstudentenstellen?“ |
| 10 | ChatGPT | Vergleich von Strategien für den erneuten Stellenimport | `02-erneuter-import.md` (DD02), Alternativbranch zur Aktualisierung | Diskussion der Unterschiede zwischen dem Löschen und erneuten Anlegen von Stellenangeboten und der Aktualisierung bereits vorhandener Datenbankeinträge. Sinngemäßer Prompt: „Welche Vor- und Nachteile haben das Ersetzen und das Aktualisieren bestehender Stellenangebote bei einem erneuten Import?“ |
| 11 | ChatGPT | Strukturierung der Contributor-Dokumentation und des Walkthroughs | Contributor-Seite, Design-Decision-Verlinkungen, Walkthrough | Beratung zur übersichtlichen Darstellung der eigenen Projektbeiträge, zur Verlinkung der Design Decisions und zur Strukturierung einer nachvollziehbaren Schritt-für-Schritt-Anleitung. Sinngemäßer Prompt: „Wie kann ich meine Projektbeiträge und die einzelnen Schritte zum Ausprobieren meiner Funktionen verständlich dokumentieren?“ |
| 12 | ChatGPT | Strukturierung der Installations- und Ausführungsanleitung | `README.md`, Abschnitt Sibel | Beratung zur verständlichen Dokumentation der Befehle zur Datenbankinitialisierung, zum Einfügen von Testdaten und zum Importieren von Stellenangeboten nach dem Klonen des Repositorys. Sinngemäßer Prompt: „Wie kann ich die benötigten Schritte und Befehle für die Einrichtung der Datenbank und den Stellenimport im README verständlich beschreiben?“ |
| 13 | Claude | Verständnis und Analyse von Merge-Konflikten | Git-Branches, konfliktbetroffene Dateien | Erklärung der Ursachen von Konflikten beim Zusammenführen verschiedener Entwicklungsbranches sowie möglicher manueller Lösungswege. Sinngemäßer Prompt: „Warum entstehen beim Zusammenführen der Branches Merge-Konflikte und wie kann ich diese manuell nachvollziehen und lösen?“ |
| 14 | Claude | Fehleranalyse und Verständnis der Testergebnisse nach dem Merge | SQLite-Datenbank, Tests, Portfolio-Dokumentation | Erklärung möglicher Probleme mit der SQLite-Datenbank nach dem Merge sowie Unterstützung beim Verständnis von Testergebnissen und der Dokumentation der Funktionsüberprüfung. Sinngemäßer Prompt: „Warum treten nach dem Merge Probleme mit der SQLite-Datenbank auf und wie kann ich überprüfen, ob meine Funktionen weiterhin korrekt arbeiten?“ |
| 15 | ChatGPT | Sprachliche Überarbeitung der Design Decision 01 | `01-datenquelle-stellen.md` | Sprachliche Überarbeitung des selbst verfassten Vergleichs der verschiedenen Datenquellen. Anschließend eigenständig geprüft und angepasst. Sinngemäßer Prompt: „Formuliere meinen Text verständlicher, ohne den fachlichen Inhalt zu verändern.“ |
| 16 | ChatGPT | Sprachliche Überarbeitung der Design Decision 02 | `02-erneuter-import.md` | Sprachliche Überarbeitung der eigenen Beschreibung und Gegenüberstellung der verschiedenen Importstrategien hinsichtlich Verständlichkeit, Rechtschreibung und Satzbau. Anschließend eigenständig geprüft und angepasst. Sinngemäßer Prompt: „Überarbeite meinen Text sprachlich, ohne die technischen Aussagen zu verändern.“ |
| 17 | ChatGPT | Sprachliche Überarbeitung der Contributor-Seite | Contributor-Seite, Walkthrough | Sprachliche Verbesserung der selbst verfassten Beschreibungen der Projektbeiträge und der Schritt-für-Schritt-Anleitung. Anschließend eigenständig geprüft und angepasst. Sinngemäßer Prompt: „Formuliere meine Beschreibungen verständlicher, ohne neue Inhalte hinzuzufügen.“ |
| 18 | ChatGPT | Sprachliche Überarbeitung des README-Abschnitts | `README.md`, Abschnitt Sibel | Sprachliche Überarbeitung der selbst verfassten Anleitung zur Datenbankinitialisierung, zum Einfügen von Testdaten und zum Stellenimport. Anschließend eigenständig geprüft und angepasst. Sinngemäßer Prompt: „Verbessere die Rechtschreibung und den Satzbau meiner Anleitung, ohne den Inhalt oder die Befehle zu verändern.“ |
| 19 | ChatGPT | Sprachliche Formulierung der Feature-Pull-Request-Beschreibung | PR #3 „Firmenprofil-Seite, REST-API und Import von Stellen aus Personio in main integrieren“ (`feature/company-api` → `main`) | Eigene Angaben zu den implementierten Funktionen, Testmöglichkeiten und Hinweisen bereitgestellt und von ChatGPT sprachlich formulieren lassen. Anschließend den Text eigenständig geprüft und eingefügt. Sinngemäßer Prompt: „Formuliere aus meinen Angaben eine verständliche Pull-Request-Beschreibung, ohne den Inhalt zu verändern.“ |
| 20 | ChatGPT | Sprachliche Formulierung der SQLite-Pull-Request-Beschreibung | PR „SQLite-Datenbank hinzufügen und .gitignore anpassen“ (`feature/sqlite-datei` → `main`) | Eigene Angaben zu den vorgenommenen Änderungen bereitgestellt und von ChatGPT sprachlich formulieren lassen. Anschließend den Text eigenständig geprüft, gekürzt und eingefügt. Sinngemäßer Prompt: „Formuliere anhand meiner Angaben eine verständliche Beschreibung für den Pull Request.“ |

