

# DD-03: Dynamische Match-Score-Berechnung

## Metadata

- **Date:** 15.12.2026
- **Team:** Uni2Work
- **Lead:** Jake Schifer
- **Status:** Accepted
- **Implementation branch:** `[matching.py]`


## Problem

Für das Dashboard (/dashboard) und die Entdecken-Seite (/entdecken) muss für jedes Unternehmen ein Match-Score in Prozent angezeigt werden; zusätzlich ist die Bewertung einzelner Werkstudentenstellen vorgesehen.

Dabei stellte sich die Frage, ob die Match-Werte fest in einer eigenen Datenbanktabelle gespeichert oder bei jedem Seitenaufruf neu berechnet werden sollen. Da Studierende ihre Skills jederzeit unter `/profile/edit` ändern können und per Import neue Stellen sowie Schlagwörter hinzukommen, wären fest gespeicherte Match-Werte schnell veraltet und müssten bei jeder Änderung neu synchronisiert werden.

Das Matching sollte deshalb immer auf dem aktuellen Stand der Datenbank basieren, ohne unnötige Redundanzen im Datenmodell zu erzeugen.

## Decision

Match-Scores werden nicht in SQLite gespeichert, sondern bei jedem Aufruf dynamisch in `matching.py` berechnet (`calculate_match`, `rank_companies`, `rank_jobs`).

Die Berechnung nutzt die bestehenden n:m-Verknüpfungen zwischen `User`, `Company`, `JobPosting` und `Skill` und vergleicht die Schlagwörter über Python-Sets. Neben dem Prozentwert liefert sie direkt die passenden und fehlenden Skills für die Anzeige im Frontend.

Dadurch sind alle Empfehlungen und Sortierungen nach Änderungen im Profil oder bei Stellen sofort aktuell.

## Options

| Option | Vorteile | Nachteile |
|---|---|---|
| Match-Scores in der Datenbank speichern | Direkter Abruf ohne erneute Berechnung | Werte veralten bei jeder Skill- oder Job-Änderung; zusätzliche Tabelle und aufwendige Synchronisierung nötig |
| Dynamische Berechnung in `matching.py` | Immer aktuelle Ergebnisse, schlankes Datenmodell, passende und fehlende Skills direkt verfügbar | Berechnung läuft bei jedem Seitenaufruf neu (bei der Projektgröße vernachlässigbar) |

Wir haben uns für die **dynamische Berechnung in `matching.py`** entschieden, da die Match-Ergebnisse nach Profil- oder Stellenänderungen automatisch aktuell bleiben und das Datenmodell übersichtlich bleibt.

## Evidence

- Implementation: `[matching.py]`
- Die Funktionen calculate_match, rank_companies und rank_jobs wurden in matching.py umgesetzt; rank_companies (inkl. calculate_match) ist in /dashboard und /entdecken eingebunden, rank_jobs in /companies/<int:company_id>.
- Lokal getestet: Nach dem Ändern der eigenen Skills unter `/profile/edit` passen sich Match-Prozentwerte und Reihenfolge auf `/dashboard` und `/entdecken` unmittelbar an.
