[← Contributors](README.md)

# Jake Schifer

## Meta-Goals

### Target grade

1,3

### Personal goals

Mein persönliches Ziel für diesen Kurs ist es nicht nur, den Kurs zu bestehen, sondern Teamarbeit und Organisation eines Full-Stack-Web Development-Projekts in der Praxis zu erlernen und den gesamten Workflow der Full-Stack-Web Development zu beherrschen. Im Fokus steht für mich die gemeinsame Projektkoordination. Ich möchte lernen, wie wir uns im Team klar absprechen, Aufgaben planen, einen Workflow über GitHub etablieren und wesentliche Entscheidungen nicht nur treffen, sondern deren Begründung nachvollziehbar dokumentieren.
Technisch möchte ich das Zusammenspiel unseres Stacks, also Datenbanken, Backend mit Python und Flask, JSON-Schnittstellen bis hin zur Template-Logik mit Jinja, vollständig anwenden können.

---

## Eidesstattliche Erklärung

**[Jake Schifer, Matrikelnr.: 77207477344]**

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

Ich habe mich um das Matching-System sowie die Dashboard- und Entdecken-Seite von Uni2Work gekümmert. Damit Studierende nicht jede Unternehmensseite einzeln durchsuchen müssen, vergleicht die App die im Profil ausgewählten Schlagwörter automatisch mit den Schlagwörtern der Unternehmen und Werkstudentenstellen und berechnet daraus einen Match-Wert in Prozent. Dafür habe ich die Matching-Logik in `matching.py` geschrieben. Sie ermittelt nicht nur den Prozentwert, sondern auch, welche Schlagwörter schon passen und welche noch fehlen, und sortiert Unternehmen sowie Stellen so, dass die besten Treffer immer ganz oben stehen. Direkt nach dem Login landen Studierende auf dem Dashboard (`/dashboard`), wo sie ihre wichtigsten Zahlen und die Top-5-Empfehlungen sehen. Auf der Entdecken-Seite (`/entdecken`) lassen sich alle Unternehmen zusätzlich nach Freitext, Branche, Standort, Unternehmensgröße, Arbeitsmodell und über die Checkbox „Nur Unternehmen, die zu meinem Profil passen“ filtern. Über die Unternehmenskarten gelangt man direkt zur Profilseite des Unternehmens oder kann eine Stelle über den „Merken“-Button in der Merkliste speichern.

**step-by-step walkthrough**

App laut README einrichten und virtuelle Umgebung aktivieren (`source .venv/bin/activate`).

1. Datenbank initialisieren und Testdaten laden: `flask init-db`, danach `flask seed-db`
2. App starten: `flask run` (bei belegtem Port 5000: `flask run --port 5001`)
3. `http://127.0.0.1:5000/` öffnen → Weiterleitung auf `/login`. Account über `/register` anlegen, einloggen und unter `/profile/edit` Skills wählen (z. B. *Python*, *Datenanalyse*, *Datenbanken*).
4. `/dashboard` öffnen: Kennzahlen, aktive Skills und Top-5-Matches absteigend nach Prozentwert prüfen.
5. Auf `/entdecken` wechseln und Filter testen (z. B. Standort, Arbeitsmodell, Checkbox *„Nur Unternehmen, die zu meinem Profil passen“*) sowie **Zurücksetzen** prüfen.
6. Auf einer Unternehmenskarte mit offener Stelle **Merken** klicken (speichert in der Merkliste) oder über **Unternehmensprofil →** die Detailseite öffnen.
7. Skills unter `/profile/edit` ändern und `/dashboard` bzw. `/entdecken` neu laden → Match-Werte und Sortierung passen sich direkt an.

### Nachweise

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Datenmodell entworfen (`docs/02-data-model.md`) und Grundtabellen (`StudyProgram`, `Skill`, `Company`, `JobPosting`, n:m-Verknüpfungstabellen) in `db.py` angelegt | [9bf1bc1](https://github.com/Jakewarumnicht/fswd-app/commit/9bf1bc1), [462347e](https://github.com/Jakewarumnicht/fswd-app/commit/462347e), [6a3bad7](https://github.com/Jakewarumnicht/fswd-app/commit/6a3bad7), [e739276](https://github.com/Jakewarumnicht/fswd-app/commit/e739276), [132d995](https://github.com/Jakewarumnicht/fswd-app/commit/132d995), [8ffff33](https://github.com/Jakewarumnicht/fswd-app/commit/8ffff33), [8c75204](https://github.com/Jakewarumnicht/fswd-app/commit/8c75204) | [Flask-SQLAlchemy Docs](https://flask-sqlalchemy.palletsprojects.com/) |
| Matching-Logik in `matching.py` gebaut: Skill-Normalisierung (`_extract_skill_names`), Set-Vergleich (`calculate_match`), Sortierung für Unternehmen (`rank_companies`) und Stellen (`rank_jobs`) | [b56ba03](https://github.com/Jakewarumnicht/fswd-app/commit/b56ba03), [869b1d1](https://github.com/Jakewarumnicht/fswd-app/commit/869b1d1), [df7f634](https://github.com/Jakewarumnicht/fswd-app/commit/df7f634), [4509bc9](https://github.com/Jakewarumnicht/fswd-app/commit/4509bc9), [5b13cce](https://github.com/Jakewarumnicht/fswd-app/commit/5b13cce), [2fad066](https://github.com/Jakewarumnicht/fswd-app/commit/2fad066), [191143c](https://github.com/Jakewarumnicht/fswd-app/commit/191143c), [66649a6](https://github.com/Jakewarumnicht/fswd-app/commit/66649a6), [d3e1e3c](https://github.com/Jakewarumnicht/fswd-app/commit/d3e1e3c), [f38b047](https://github.com/Jakewarumnicht/fswd-app/commit/f38b047), [a116612](https://github.com/Jakewarumnicht/fswd-app/commit/a116612) | [Python Set Types](https://docs.python.org/3/library/stdtypes.html#set) |
| Matching- und Filter-Routen in `app.py` umgesetzt: Skill-Abruf (`_get_current_student_skills`), `/dashboard`, `/entdecken` (SQLAlchemy-Filter & Dropdown-Optionen) und Detail-Logik | [92a0aa1](https://github.com/Jakewarumnicht/fswd-app/commit/92a0aa1), [2775cb7](https://github.com/Jakewarumnicht/fswd-app/commit/2775cb7), [ea6e0dd](https://github.com/Jakewarumnicht/fswd-app/commit/ea6e0dd), [8a8c163](https://github.com/Jakewarumnicht/fswd-app/commit/8a8c163), [1361a34](https://github.com/Jakewarumnicht/fswd-app/commit/1361a34), [8c7d820](https://github.com/Jakewarumnicht/fswd-app/commit/8c7d820), [0cd9ec3](https://github.com/Jakewarumnicht/fswd-app/commit/0cd9ec3), [f80dad4](https://github.com/Jakewarumnicht/fswd-app/commit/f80dad4), [8e5a45e](https://github.com/Jakewarumnicht/fswd-app/commit/8e5a45e), [2e2c267](https://github.com/Jakewarumnicht/fswd-app/commit/2e2c267), [ac55603](https://github.com/Jakewarumnicht/fswd-app/commit/ac55603) | [Flask Docs](https://flask.palletsprojects.com/en/stable/) |
| Dashboard-Template (`templates/dashboard.html`) mit Kennzahlen und Top-Matches erstellt | [54c4023](https://github.com/Jakewarumnicht/fswd-app/commit/54c4023), [5e464f8](https://github.com/Jakewarumnicht/fswd-app/commit/5e464f8), [d6ef1d3](https://github.com/Jakewarumnicht/fswd-app/commit/d6ef1d3), [a61f848](https://github.com/Jakewarumnicht/fswd-app/commit/a61f848), [7bb68bc](https://github.com/Jakewarumnicht/fswd-app/commit/7bb68bc), [a1312c4](https://github.com/Jakewarumnicht/fswd-app/commit/a1312c4), [60db306](https://github.com/Jakewarumnicht/fswd-app/commit/60db306) | [Bootstrap 5 Docs](https://getbootstrap.com/docs/5.3/) |
| Entdecken-Template (`templates/entdecken.html`) mit Such- und Filterformular, aktiven Profil-Skills, Match-Karten und Layout-Korrekturen umgesetzt | [7922a31](https://github.com/Jakewarumnicht/fswd-app/commit/7922a31), [69c3a21](https://github.com/Jakewarumnicht/fswd-app/commit/69c3a21), [f58df75](https://github.com/Jakewarumnicht/fswd-app/commit/f58df75), [d015b46](https://github.com/Jakewarumnicht/fswd-app/commit/d015b46), [f467381](https://github.com/Jakewarumnicht/fswd-app/commit/f467381), [1c2a385](https://github.com/Jakewarumnicht/fswd-app/commit/1c2a385), [15f4377](https://github.com/Jakewarumnicht/fswd-app/commit/15f4377), [c48e219](https://github.com/Jakewarumnicht/fswd-app/commit/c48e219), [7ab985b](https://github.com/Jakewarumnicht/fswd-app/commit/7ab985b), [ec3b933](https://github.com/Jakewarumnicht/fswd-app/commit/ec3b933), [e44d274](https://github.com/Jakewarumnicht/fswd-app/commit/e44d274) | [Jinja2 Docs](https://jinja.palletsprojects.com/) |

---

## Portfolio Ownership

I owned Portfolio **C** in our **4-person** team.

| Portfolio Task | Proof |
| :-- | :-- |
| **User Experience** | |
| Einheitliche Navigation und Seitenaufbau | [6c24d21](https://github.com/Jakewarumnicht/fswd-app/commit/6c24d21), [4e187f8](https://github.com/Jakewarumnicht/fswd-app/commit/4e187f8): Gemeinsames UI-Design (`Uni2Work_UI.pdf`) als Grundlage hinterlegt |
| | [05fe8d8](https://github.com/Jakewarumnicht/fswd-app/commit/05fe8d8), [9462146](https://github.com/Jakewarumnicht/fswd-app/commit/9462146), [e0f0d8c](https://github.com/Jakewarumnicht/fswd-app/commit/e0f0d8c), [554fa85](https://github.com/Jakewarumnicht/fswd-app/commit/554fa85), [c7b89c6](https://github.com/Jakewarumnicht/fswd-app/commit/c7b89c6): Zentrale Bootstrap-5-Sidebar in `base.html` aufgebaut ([DD-04](../design-decision/04-Einheitliches-Layout-und-Navi.md)) |
| | [24fe3d9](https://github.com/Jakewarumnicht/fswd-app/commit/24fe3d9), [2e1824a](https://github.com/Jakewarumnicht/fswd-app/commit/2e1824a), [7b87181](https://github.com/Jakewarumnicht/fswd-app/commit/7b87181), [e44d274](https://github.com/Jakewarumnicht/fswd-app/commit/e44d274): Doppelte Sidebars und überflüssige Layout-Tags aus `dashboard.html` und `entdecken.html` entfernt, Filter-Ausrichtung korrigiert |
| Verständlicher Hauptablauf & einheitliche Begriffe | [e2d76f9](https://github.com/Jakewarumnicht/fswd-app/commit/e2d76f9), [6de1ba0](https://github.com/Jakewarumnicht/fswd-app/commit/6de1ba0), [6bbef96](https://github.com/Jakewarumnicht/fswd-app/commit/6bbef96): Navigationslinks vereinheitlicht (*Dashboard*, *Entdecken*, *Merkliste*, *Mein Profil*) |
| | [bcef7bc](https://github.com/Jakewarumnicht/fswd-app/commit/bcef7bc): Weiterleitung nach Start/Login in `app.py` korrigiert |
| | *15.12.:* Kompletten Nutzerfluss (`/login` → `/dashboard` → `/entdecken` → `/bookmarks` → `/profile`) lokal getestet |
| **Design + Code Coherence** | |
| Einheitliche Struktur, Login-Ablauf & Abhängigkeiten | [18bd826](https://github.com/Jakewarumnicht/fswd-app/commit/18bd826), [45668e1](https://github.com/Jakewarumnicht/fswd-app/commit/45668e1): Registrierungsablauf in `app.py` bereinigt; [f0c7c95](https://github.com/Jakewarumnicht/fswd-app/commit/f0c7c95): ungenutzte Test-CSS/HTML entfernt |
| | [f8ca722](https://github.com/Jakewarumnicht/fswd-app/commit/f8ca722), [1666e49](https://github.com/Jakewarumnicht/fswd-app/commit/1666e49), [3798d42](https://github.com/Jakewarumnicht/fswd-app/commit/3798d42), [4717736](https://github.com/Jakewarumnicht/fswd-app/commit/4717736): `requirements.txt` für einheitliche lokale Ausführung gepflegt |
| | *15.12.:* Templates geprüft – kein eigenes JavaScript enthalten (nur Standard-Bootstrap-5-Bundle in `base.html`) |
| **Mergen & Integration** | |
| Branches zusammenführen & Lauffähigkeit prüfen | [621081e](https://github.com/Jakewarumnicht/fswd-app/commit/621081e) (08.11., PR #2), [8a29316](https://github.com/Jakewarumnicht/fswd-app/commit/8a29316) (23.11.), [3e53c64](https://github.com/Jakewarumnicht/fswd-app/commit/3e53c64), [dcc7735](https://github.com/Jakewarumnicht/fswd-app/commit/dcc7735) (14.12.): Branches zusammengeführt und lokal mit `flask run` geprüft |

---

## Design Decisions that I led

- [03-Match-Score-Berechnung.md](../design-decisions/03-Match-Score-Berechnung.md)
- [04-Einheitliches-Layout-und-Navi.md](../design-decisions/04-Einheitliches-Layout-und-Navi.md)

---

## AI Directory

[You must maintain a comprehensive AI Directory, as per [FB1 Regulations on Generative AI Use](../assets/pdf/FB1_KI_Regelung_DE_ENG.pdf). "Catch-all" disclosure (like "AI Tool used for bugfixing") is generally not sufficient. You may list an *AI Tool* multiple times, e.g., if you have used it for different purposes / in different parts of your project. Any use of Agentic AI is **strictly prohibited**.]

| #   | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :--     | :--            | :--                             | :--                         |
| 01  |         |                |                                 |                             |
| 02  |         |                |                                 |                             |
| ... |         |                |                                 |                             |
