
# DD-07: Bookmark-Persistenz mit SQLAlchemy

## Metadata

- **Date:** 14.12.2026
- **Team:** Uni2Work
- **Lead:** Sibel Cetinsoy
- **Status:** Accepted
- **Implementation branch:** `feature/bookmarks`

## Problem

Für die Merkliste müssen gespeicherte Einträge dauerhaft in der Datenbank abgelegt werden. Die erste Umsetzung verwendete dafür direkte SQLite-Abfragen über `sqlite3`.

Im weiteren Projektverlauf wurde die gemeinsame Datenbankstruktur jedoch mit SQLAlchemy umgesetzt. Dadurch hätte die Bookmark-Funktion mit einer separaten Datenbanklogik gearbeitet und es wären zwei unterschiedliche Ansätze für den Datenzugriff innerhalb derselben Anwendung entstanden.

Die Bookmark-Funktion sollte deshalb in das gemeinsame Datenmodell integriert werden.

## Decision

Die Bookmark-Funktion wird mit SQLAlchemy umgesetzt und als eigenes `Bookmark`-Model in die bestehende Datenbank integriert.

Die Routen für das Anzeigen, Hinzufügen, Ändern und Löschen von Bookmarks greifen über das SQLAlchemy-Model und die gemeinsame `db.session` auf die Datenbank zu.

Dadurch verwendet die Bookmark-Funktion dieselbe Datenbankstruktur und denselben Datenzugriff wie die übrige Anwendung.

## Options

| Option | Vorteile | Nachteile |
|---|---|---|
| Direkte SQLite-Abfragen mit `sqlite3` | Einfache und schnelle erste Umsetzung | Separate Datenbanklogik, nicht einheitlich mit dem restlichen Projekt |
| SQLAlchemy-Model für Bookmarks | Einheitlicher Datenzugriff, Integration in das gemeinsame Datenmodell, Beziehungen zu Unternehmen und Nutzern möglich | Bestehender Bookmark-Code musste angepasst werden |

Wir haben uns für **SQLAlchemy** entschieden, da das restliche Projekt ebenfalls SQLAlchemy verwendet und dadurch eine einheitliche Datenbankstruktur entsteht.

## Evidence

- Implementation: `feature/bookmarks`
- Die ursprüngliche Bookmark-Umsetzung verwendete direkte `sqlite3`-Abfragen.
- Im weiteren Projektverlauf wurde die Bookmark-Funktion auf das gemeinsame SQLAlchemy-Datenmodell umgestellt und anschließend erfolgreich getestet.

### Git Commits

- [8a674c5](https://github.com/Jakewarumnicht/fswd-app/commit/8a674c5) - Erstellung der ursprünglichen Bookmark-Datenbanktabelle.
- [2878198](https://github.com/Jakewarumnicht/fswd-app/commit/2878198) - Implementierung der Speicherfunktion.
- [7d09799](https://github.com/Jakewarumnicht/fswd-app/commit/7d09799) - Überarbeitung der Datenbankoperationen.
- [c8607bf](https://github.com/Jakewarumnicht/fswd-app/commit/c8607bf) - Dokumentation der Design Decision.
- [983cca8](https://github.com/Jakewarumnicht/fswd-app/commit/983cca8) - Umstellung auf unternehmensbezogene Bookmarks und Vermeidung doppelter Einträge.

KI-Unterstützung: siehe [AI Directory](../contributors/sibel-cetinsoy.md#ai-directory).
