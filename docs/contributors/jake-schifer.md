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

**In addition**, supply ample proof of ownership, primarily through exemplary git commit traces. For every vertical feature you owned, maintain a table like this.]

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
