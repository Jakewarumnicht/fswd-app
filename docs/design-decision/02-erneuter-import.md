# 02: Was passiert beim erneuten Import?

## Meta

- Status: Decided
- Updated: 15.12.2026

## Problem statement

Der Import wird wiederholt ausgeführt, damit die Stellenangebote bei Uni2Work aktuell bleiben. In der ersten Version wurden beim erneuten Import alle Stellen doppelt angelegt. Beim erneuten Import dürfen keine Duplikate entstehen, neue Stellen müssen hinzugefügt und nicht mehr verfügbare Stellen entfernt werden. Außerdem müssen die Skills der Stellen neu zugeordnet werden.

## Decision

Ich habe mich dafür entschieden, vor jedem Import alle alten Stellen der Firma zu löschen und die Stellen aus dem Feed neu anzulegen (Commit 5852e5c). Diese Lösung benötigt nur zwei Zeilen Code und erfüllt alle Anforderungen, während die Alternative deutlich mehr Code benötigt.

Die Entscheidung habe ich getroffen, da ich für den Import zuständig bin.

Der Nachteil ist, dass die Stellen bei jedem Import neue IDs bekommen, wie mein Test bei 1KOMMA5° gezeigt hat (vorher 8 bis 28, danach 34 bis 54). Aktuell ist das kein Problem, da die Merkliste laut Datenmodell nur Firmen speichert, aber falls später einzelne Stellen gemerkt werden können, müsste auf die bereits implementierte Alternative (Branch dd-02-aktualisieren) umgestellt werden.

### Überarbeitung am 15.12.2026

Da Sibels Merkliste die job_id einzelner Stellen statt nur der Firmen speichert, habe ich mich am 15.12. mit ihr abgesprochen. Sie bevorzugt das Aktualisieren statt des Ersetzens von Stellen, damit gemerkte Stellen nicht verloren gehen. Deshalb habe ich die vorbereitete Alternative aus dem Branch dd-02-aktualisieren (Commit fe34294) in den Branch feature/import-aktualisieren übernommen (Merge-Commit f953d4d). Zum Test habe ich 1KOMMA5° zweimal importiert. Die Stellen-IDs blieben unverändert bei 4 bis 23, während sie beim bisherigen Ansatz „Löschen und neu anlegen“ von 8–28 auf 34–54 wechselten. Ein Restrisiko besteht weiterhin, da Stellen, die nicht mehr im Feed enthalten sind, gelöscht werden. Die Merkliste muss deshalb fehlende Stellen abfangen. Diesen Hinweis gebe ich an Sibel weiter.

## Regarded options

| Kriterium | Löschen und neu anlegen | Aktualisieren (gewählt seit 15.12.) | Ohne Prüfung neu anlegen (erste Version) |
|---|---|---|---|
| Keine Duplikate | Ja | Ja | Nein, alle Stellen doppelt |
| Neue Stellen kommen dazu | Ja | Ja | Ja |
| Entfernte Stellen verschwinden | Ja | Ja | Nein |
| IDs bleiben gleich | Nein, 8–28 → 34–54 | Ja, 34–54 → 34–54; 4–23 → 4–23 | – |
| Code-Aufwand | gering, 2 Zeilen | höher, 16 Zeilen neu | gering |
| Nachweis | Commit 5852e5c | Branch dd-02-aktualisieren, Commit fe34294; Branch feature/import-aktualisieren, Merge-Commit f953d4d | Commit 18324f2 |