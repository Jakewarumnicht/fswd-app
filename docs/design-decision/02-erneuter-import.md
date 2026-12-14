# 02: Was passiert beim erneuten Import?

## Meta

- Status: Decided
- Updated: 13.12.2026

## Problem statement

Der Import wird wiederholt ausgeführt, damit die Stellenangebote bei Uni2Work aktuell bleiben. In der ersten Version wurden beim erneuten Import alle Stellen doppelt angelegt. Beim erneuten Import dürfen keine Duplikate entstehen, neue Stellen müssen hinzugefügt und nicht mehr verfügbare Stellen entfernt werden. Außerdem müssen die Skills der Stellen neu zugeordnet werden.

## Decision

Ich habe mich dafür entschieden, vor jedem Import alle alten Stellen der Firma zu löschen und die Stellen aus dem Feed neu anzulegen (Commit 5852e5c). Diese Lösung benötigt nur zwei Zeilen Code und erfüllt alle Anforderungen, während die Alternative deutlich mehr Code benötigt.

Die Entscheidung habe ich getroffen, da ich für den Import zuständig bin.

Der Nachteil ist, dass die Stellen bei jedem Import neue IDs bekommen, wie mein Test bei 1KOMMA5° gezeigt hat (vorher 8 bis 28, danach 34 bis 54). Aktuell ist das kein Problem, da die Merkliste laut Datenmodell nur Firmen speichert, aber falls später einzelne Stellen gemerkt werden können, müsste auf die bereits implementierte Alternative (Branch dd-02-aktualisieren) umgestellt werden.

## Regarded options

| Kriterium | Löschen und neu anlegen | Aktualisieren | Ohne Prüfung neu anlegen (erste Version) |
|---|---|---|---|
| Keine Duplikate | Ja | Ja | Nein, alle Stellen doppelt |
| Neue Stellen kommen dazu | Ja | Ja | Ja |
| Entfernte Stellen verschwinden | Ja | Ja | Nein |
| IDs bleiben gleich | Nein, 8–28 → 34–54 | Ja, 34–54 → 34–54 | – |
| Code-Aufwand | gering, 2 Zeilen | höher, 16 Zeilen neu | gering |
| Nachweis | Commit 5852e5c | Branch dd-02-aktualisieren, Commit fe34294 | Commit 18324f2 |