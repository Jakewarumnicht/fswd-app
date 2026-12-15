[← Contributors](README.md)

# Sibel Cetinsoy

## Meta-Goals

### Target grade

1,7

### Personal goals

Mein persönliches Ziel ist es, im Laufe des Projekts sicherer im Umgang mit Git und GitHub zu werden und den gesamten Ablauf von Branches, Commits, Pull Requests und Merges besser zu verstehen.

Außerdem möchte ich nachvollziehen können, wie eine vollständige Webanwendung technisch aufgebaut ist und wie Frontend, Backend und Datenbank miteinander zusammenspielen.

Im Projekt möchte ich mindestens ein eigenes Feature möglichst selbstständig umsetzen und anschließend auch erklären können, wie dieses technisch funktioniert und welche Entscheidungen dabei getroffen wurden.

Gleichzeitig möchte ich meine Kenntnisse in Python und Flask weiter ausbauen und insgesamt mehr Sicherheit bei der gemeinsamen Entwicklung im Team gewinnen.

---

## Eidesstattliche Erklärung

**Sibel Cetinsoy, Matrikelnr.: 77203156917**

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

Mein Vertical Feature ist die **Merkliste für Unternehmen und Werkstudentenstellen**.

Studierende können interessante Unternehmen über die Entdecken-Seite speichern und in ihrer persönlichen Merkliste verwalten. Die aktuell verfügbaren Werkstudentenstellen werden automatisch angezeigt. Auch Unternehmen ohne offene Stellen können gespeichert werden.

Für jedes gespeicherte Unternehmen können ein Bewerbungsstatus und eine persönliche Notiz hinterlegt werden. Unternehmen können außerdem wieder entfernt werden. Durch die Prüfung der Benutzer-ID und Unternehmens-ID werden doppelte Einträge bei wiederholtem Speichern vermieden.

Die Daten werden über SQLAlchemy in der gemeinsamen SQLite-Datenbank gespeichert und dem aktuell eingeloggten Nutzer zugeordnet.

### Entwicklung des Features

**Vorher:**

- Speicherung einzelner Werkstudentenstellen.
- Direkter Datenbankzugriff über sqlite3.
- Fest hinterlegte Benutzer-ID.
- Keine einheitliche Gestaltung der Merkliste.

**Nachher:**

- Speicherung ganzer Unternehmen mit und ohne offene Stellen.
- Automatische Anzeige verfügbarer Werkstudentenstellen.
- Integration in das gemeinsame SQLAlchemy-Datenmodell.
- Benutzerbezogene Merkliste durch Login-Anbindung.
- Vermeidung doppelter Einträge bei wiederholtem Speichern.
- Einheitliche Gestaltung mit Bootstrap und CSS.

Die Weiterentwicklung ist anhand der Commit-Historie nachvollziehbar. Die Entscheidung, die Bookmark-Funktion statt mit direkten `sqlite3`-Abfragen mit dem gemeinsamen SQLAlchemy-Datenmodell umzusetzen, ist in [DD-07](../design-decision/07-bookmark-sqlalchemy.md) dokumentiert. Die Entscheidung für vordefinierte Statuswerte statt freier Texteingabe ist in [DD-08](../design-decision/08-bookmark-status.md) dokumentiert.

### Walkthrough

1. Mit dem Testkonto `student@test.de` anmelden.
2. Die Entdecken-Seite `/entdecken` öffnen.
3. Bei einem Unternehmen auf „Merken“ klicken.
4. Das Unternehmen erscheint in der persönlichen Merkliste.
5. Die aktuell verfügbaren Werkstudentenstellen werden automatisch angezeigt.
6. Ein Unternehmen ohne offene Stellen kann ebenfalls gespeichert werden.
7. Erneutes Speichern desselben Unternehmens erzeugt keinen weiteren Eintrag.
8. Den Bewerbungsstatus zwischen `gemerkt`, `beworben`, `interview` und `abgelehnt` ändern.
9. Eine persönliche Notiz eingeben und speichern.
10. Die Seite neu laden und die gespeicherten Änderungen überprüfen.
11. Über den Entfernen-Button ein Unternehmen aus der Merkliste löschen.

### Activities and Proof

| Activities | Datum | Proof, e.g. git commits | Sources used |
| :-- | :-- | :-- | :-- |
| Bookmark-Datenbanktabelle mit direktem SQLite-Zugriff erstellt | 10.12.2026 | [8a674c5](https://github.com/Jakewarumnicht/fswd-app/commit/8a674c5) | SQLite |
| Funktion zum Speichern von Bookmarks implementiert | 10.12.2026 / 11.12.2026 | [2878198](https://github.com/Jakewarumnicht/fswd-app/commit/2878198), [9a16bdb](https://github.com/Jakewarumnicht/fswd-app/commit/9a16bdb) | Python, Flask |
| Gespeicherte Bookmarks abgerufen und angezeigt | 10.12.2026 / 11.12.2026 | [493dc47](https://github.com/Jakewarumnicht/fswd-app/commit/493dc47), [2924138](https://github.com/Jakewarumnicht/fswd-app/commit/2924138), [702334c](https://github.com/Jakewarumnicht/fswd-app/commit/702334c) | Flask, Jinja2 |
| Löschen von Bookmarks implementiert | 10.12.2026 / 11.12.2026 | [af0bcae](https://github.com/Jakewarumnicht/fswd-app/commit/af0bcae), [4951da3](https://github.com/Jakewarumnicht/fswd-app/commit/4951da3), [eb497a6](https://github.com/Jakewarumnicht/fswd-app/commit/eb497a6) | Flask |
| Bewerbungsstatus implementiert | 10.12.2026 / 11.12.2026 | [db9b3d3](https://github.com/Jakewarumnicht/fswd-app/commit/db9b3d3), [1546706](https://github.com/Jakewarumnicht/fswd-app/commit/1546706), [374b20e](https://github.com/Jakewarumnicht/fswd-app/commit/374b20e) | Flask, HTML |
| Persönliche Notizen implementiert | 10.12.2026 / 11.12.2026 | [3dbf44f](https://github.com/Jakewarumnicht/fswd-app/commit/3dbf44f), [4eb2b4e](https://github.com/Jakewarumnicht/fswd-app/commit/4eb2b4e), [b3e305b](https://github.com/Jakewarumnicht/fswd-app/commit/b3e305b) | Flask, HTML |
| Datenbankoperationen überarbeitet | 11.12.2026 | [7d09799](https://github.com/Jakewarumnicht/fswd-app/commit/7d09799) | Python |
| Merkliste mit Bootstrap gestaltet | 14.12.2026 | [596f1e0](https://github.com/Jakewarumnicht/fswd-app/commit/596f1e0) | Bootstrap |
| Design Decision 07 zur Bookmark-Persistenz dokumentiert | 14.12.2026 | [c8607bf](https://github.com/Jakewarumnicht/fswd-app/commit/c8607bf) | Projektdokumentation |
| Design Decision 08 zu den Statuswerten dokumentiert | 14.12.2026 | [8cf70ea](https://github.com/Jakewarumnicht/fswd-app/commit/8cf70ea) | Projektdokumentation |
| Merkliste auf Unternehmensebene umgestellt | 15.12.2026 | [983cca8](https://github.com/Jakewarumnicht/fswd-app/commit/983cca8) | Flask, SQLAlchemy |
| Merken-Button auf der Entdecken-Seite angebunden | 15.12.2026 | [983cca8](https://github.com/Jakewarumnicht/fswd-app/commit/983cca8) | Flask, Jinja2 |
| Doppelte Unternehmenseinträge bei wiederholtem Speichern verhindert | 15.12.2026 | [983cca8](https://github.com/Jakewarumnicht/fswd-app/commit/983cca8) | SQLAlchemy |

---

## Portfolio Ownership

I owned Portfolio **D** in our **4-person team**.

Mein Schwerpunkt lag auf der Qualität und Nachvollziehbarkeit der Projektdokumentation sowie auf der Vorbereitung des Repositories für die Abgabe.

Zusätzlich habe ich zur Vereinheitlichung der Benutzeroberfläche beigetragen und die gemeinsam abgestimmten CSS-Anpassungen umgesetzt.

| Portfolio Task | Datum | Proof |
| :-- | :-- | :-- |
| **Documentation Quality** | | |
| Problemstellung und Lösungsbeschreibung überarbeitet | 26.10.2026 | [4014f01](https://github.com/Jakewarumnicht/fswd-app/commit/4014f01) |
| Persönliche Contributor Page gepflegt | 29.10.2026 / 08.11.2026 | [e4f003a](https://github.com/Jakewarumnicht/fswd-app/commit/e4f003a), [931ad4b](https://github.com/Jakewarumnicht/fswd-app/commit/931ad4b) |
| Value Proposition überarbeitet | 08.11.2026 | [24c101c](https://github.com/Jakewarumnicht/fswd-app/commit/24c101c) |
| Design Decision 07 dokumentiert | 14.12.2026 | [c8607bf](https://github.com/Jakewarumnicht/fswd-app/commit/c8607bf) |
| Design Decision 08 dokumentiert | 14.12.2026 | [8cf70ea](https://github.com/Jakewarumnicht/fswd-app/commit/8cf70ea) |
| README aktualisiert | 14.12.2026 | [9fd4e0a](https://github.com/Jakewarumnicht/fswd-app/commit/9fd4e0a) |
| **Repository Delivery** | | |
| Regelmäßige Commits und Pushes | 10.12.2026 bis 15.12.2026 | `feature/bookmarks` |
| Lokale Funktionstests | | Bookmark, Login und REST-API |
| Integrationstest nach dem Team-Merge | | Bookmark, Login und REST-API |
| Kontrolle technischer Anforderungen | | Prüfung auf eigenes JavaScript und TypeScript sowie Kontrolle der lokalen SQLite-Datenbank |
| **Additional contributions** | | |
| Einheitliches Button-Design | 15.12.2026 | [7e44a8f](https://github.com/Jakewarumnicht/fswd-app/commit/7e44a8f) |
| Karten und Eingabefelder gestaltet | 15.12.2026 | [9e27605](https://github.com/Jakewarumnicht/fswd-app/commit/9e27605) |
| Linkfarben angepasst | 15.12.2026 | [2f5741f](https://github.com/Jakewarumnicht/fswd-app/commit/2f5741f) |
| Unterüberschriften gestaltet | 15.12.2026 | [787b32b](https://github.com/Jakewarumnicht/fswd-app/commit/787b32b) |
| Skill-Checkboxen zweispaltig angeordnet | 15.12.2026 | [1924a55](https://github.com/Jakewarumnicht/fswd-app/commit/1924a55) |
| Login-Seite gestaltet | 15.12.2026 | [642a3c4](https://github.com/Jakewarumnicht/fswd-app/commit/642a3c4) |
| Registrierungsseite gestaltet | 15.12.2026 | [73a757e](https://github.com/Jakewarumnicht/fswd-app/commit/73a757e) |
| Profilseite gestaltet | 15.12.2026 | [03b3b32](https://github.com/Jakewarumnicht/fswd-app/commit/03b3b32) |
| Profil-bearbeiten-Seite gestaltet | 15.12.2026 | [f110faf](https://github.com/Jakewarumnicht/fswd-app/commit/f110faf) |
| Formularbeschriftungen angepasst | 15.12.2026 | [39deed1](https://github.com/Jakewarumnicht/fswd-app/commit/39deed1) |

---

## Design Decisions that I led

- [07: Bookmark-Persistenz mit SQLAlchemy](../design-decision/07-bookmark-sqlalchemy.md): Abwägung zwischen direkten SQLite-Abfragen mit `sqlite3` und einem SQLAlchemy-Model. Entscheidung für SQLAlchemy, damit die Bookmark-Funktion dieselbe Datenbankstruktur und denselben Datenzugriff wie die übrige Anwendung nutzt. Nachweise: [8a674c5](https://github.com/Jakewarumnicht/fswd-app/commit/8a674c5) (10.12.), [2878198](https://github.com/Jakewarumnicht/fswd-app/commit/2878198) (10.12.), [7d09799](https://github.com/Jakewarumnicht/fswd-app/commit/7d09799) (11.12.), [c8607bf](https://github.com/Jakewarumnicht/fswd-app/commit/c8607bf) (14.12.), [983cca8](https://github.com/Jakewarumnicht/fswd-app/commit/983cca8) (15.12.).
- [08: Vordefinierte Statuswerte für Bookmarks](../design-decision/08-bookmark-status.md): Abwägung zwischen freier Texteingabe und vordefinierten Statuswerten (*gemerkt*, *beworben*, *interview*, *abgelehnt*). Entscheidung für feste Werte, die über ein Auswahlfeld geändert werden, damit die Einträge einheitlich gespeichert werden und die Bedienung einfacher ist. Nachweise: [db9b3d3](https://github.com/Jakewarumnicht/fswd-app/commit/db9b3d3) (10.12.), [1546706](https://github.com/Jakewarumnicht/fswd-app/commit/1546706) (11.12.), [374b20e](https://github.com/Jakewarumnicht/fswd-app/commit/374b20e) (11.12.), [8cf70ea](https://github.com/Jakewarumnicht/fswd-app/commit/8cf70ea) (14.12.).

---

## Persönliche Reflexion

### Herausforderungen

Eine meiner größten Herausforderungen war die Umstellung der Merkliste von einzelnen Werkstudentenstellen auf ganze Unternehmen. Dafür mussten sowohl die Datenbankstruktur als auch die Flask-Routen und HTML-Templates angepasst werden.

Auch die Integration in das gemeinsame SQLAlchemy-Datenmodell war anfangs eine Herausforderung, da ich zunächst mit direkten SQLite-Abfragen gearbeitet hatte.

Der Umgang mit Git und GitHub war insbesondere bei Merge-Konflikten und der Zusammenführung unterschiedlicher Branches anspruchsvoll. Im Laufe des Projekts konnte ich diese Abläufe jedoch immer besser nachvollziehen.

### Was mir leichter gefallen ist

Die Gestaltung der Benutzeroberfläche mit HTML, CSS und Bootstrap fiel mir vergleichsweise leicht. Auch die Umsetzung einzelner Funktionen, wie das Hinzufügen persönlicher Notizen oder die Auswahl des Bewerbungsstatus, konnte ich mit zunehmender Erfahrung besser nachvollziehen.

### Was gut funktioniert hat

Besonders gut funktioniert hat die schrittweise Entwicklung der Merkliste. Durch regelmäßige lokale Tests konnte ich Fehler erkennen und die Funktionen nach und nach verbessern.

Auch die Abstimmung innerhalb der Gruppe bezüglich der einheitlichen Benutzeroberfläche und der gemeinsamen Datenbankstruktur war für die Weiterentwicklung hilfreich.

### Persönlicher Lernfortschritt

Durch das Projekt habe ich ein besseres Verständnis dafür entwickelt, wie Frontend, Backend und Datenbank miteinander verbunden sind. Außerdem fühle ich mich im Umgang mit Git, GitHub und der gemeinsamen Entwicklung im Team deutlich sicherer als zu Beginn des Semesters.

Bei zukünftigen Projekten würde ich die gemeinsame Datenbankstruktur früher abstimmen und mehr Zeit für die Zusammenführung der einzelnen Features einplanen.

---

## AI Directory

| # | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :-- | :-- | :-- | :-- |
| 01 | [ChatGPT](https://chatgpt.com) | Verständnis der Bookmark-Datenstruktur und Abwägung technischer Lösungsansätze | `db.py`, `app.py`, DD-07, DD-08 | Erklärung der Zusammenhänge zwischen Bookmark, User und JobPosting sowie der Nutzung von SQLAlchemy. Vergleich zwischen direktem SQLite-Zugriff und SQLAlchemy sowie zwischen freien und vordefinierten Statuswerten. Sinngemäßer Prompt: „Wie funktioniert die Verknüpfung der Merkliste mit dem eingeloggten Nutzer und warum wird dafür ein Foreign Key benötigt?“ Die Entscheidungen wurden selbst getroffen, der Code wurde selbst geschrieben. |
| 02 | [ChatGPT](https://chatgpt.com) | Verständnis und Fehlersuche bei der Bookmark-Funktion | `app.py`, `db.py`, `templates/bookmarks.html`, `forms.py` | Erklärungen zu den Bookmark-Routen, zur Login-Anbindung und zu technischen Zusammenhängen sowie Hinweise zur Eingrenzung von Fehlern. Der Code wurde selbst geschrieben, angepasst und lokal getestet. |
| 03 | [ChatGPT](https://chatgpt.com) | Verständnis von Git und GitHub| `feature/bookmarks`| Erklärungen zu Branches, Merge-Konflikten, Commits und Push-Vorgängen. Die Git-Befehle wurden selbst im Terminal bzw. in VS Code ausgeführt. |
| 04 | [ChatGPT](https://chatgpt.com) | Unterstützung bei Struktur und Formulierung der Dokumentation | Design Decisions, README, Contributor Page | Unterstützung bei Aufbau und sprachlicher Überarbeitung der Dokumentation. Die Angaben wurden anhand des tatsächlich umgesetzten Projektstands geprüft. |

Es wurde kein Code von der KI generiert. ChatGPT wurde für Erklärungen, Recherche, Ideenfindung und Hilfestellung bei Problemen genutzt und hatte keinen Zugriff auf das Repository.