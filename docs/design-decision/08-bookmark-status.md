
# DD-08: Vordefinierte Statuswerte für Bookmarks

## Metadata

- **Date:** 14.12.2026
- **Team:** Uni2Work
- **Lead:** Sibel Cetinsoy
- **Status:** Accepted
- **Implementation branch:** `feature/bookmarks`

## Problem

In der Merkliste sollen Studierende sehen können, wie weit sie im Bewerbungsprozess bei einem gespeicherten Unternehmen sind.

Dafür musste ich entscheiden, ob man den Status frei eintippen kann oder ob feste Auswahlmöglichkeiten sinnvoller sind.

Bei einer freien Eingabe könnten schnell unterschiedliche Begriffe oder Schreibweisen entstehen. Dadurch wäre es später schwieriger, die Einträge einheitlich anzuzeigen oder weiterzuverarbeiten.

## Decision

Ich habe mich deshalb für feste Statuswerte entschieden:

- `gemerkt`
- `beworben`
- `interview`
- `abgelehnt`

Der Status wird in der Merkliste über ein Auswahlfeld geändert und in der Datenbank gespeichert.

So bleiben die Einträge einheitlich und die Bedienung ist einfacher.

## Options

| Option | Vorteil | Nachteil |
|---|---|---|
| Freie Eingabe | Nutzer können alles selbst eintragen | Unterschiedliche Begriffe und Schreibweisen |
| Feste Statuswerte | Einfacher zu bedienen und einheitlich gespeichert | Weniger flexibel |

Ich habe die festen Statuswerte gewählt, weil für die Merkliste diese vier Zustände für den aktuellen Umfang ausreichen.

## Evidence

- Implementation: `feature/bookmarks`
- Die Statuswerte sind im Bookmark-Formular als Auswahlfeld umgesetzt.
- Änderungen werden gespeichert und danach wieder in der Merkliste angezeigt.
- Die Statusänderung und die dauerhafte Speicherung wurden erfolgreich getestet.

### Git Commits

- [db9b3d3](https://github.com/Jakewarumnicht/fswd-app/commit/db9b3d3) - Erstellung der Funktion zur Statusänderung.
- [1546706](https://github.com/Jakewarumnicht/fswd-app/commit/1546706) - Implementierung der Route zur Statusänderung.
- [374b20e](https://github.com/Jakewarumnicht/fswd-app/commit/374b20e) - Integration des Auswahlfeldes in die Merkliste.
- [8cf70ea](https://github.com/Jakewarumnicht/fswd-app/commit/8cf70ea) - Dokumentation der Design Decision.
- [983cca8](https://github.com/Jakewarumnicht/fswd-app/commit/983cca8) - Anpassung der Statusverwaltung an unternehmensbezogene Bookmarks.

KI-Unterstützung: siehe [AI Directory](../contributors/sibel-cetinsoy.md#ai-directory).
