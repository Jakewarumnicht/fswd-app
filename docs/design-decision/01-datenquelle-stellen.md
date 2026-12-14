# 01: Woher kommen die Stellen?

## Meta

- Status: Decided
- Updated: 13.12.2026

## Problem statement

Da Unternehmen bei Uni2Work kein eigenes Konto haben und keine Stellen manuell eintragen, müssen Werkstudentenstellen automatisch von den Unternehmenswebsites importiert werden. Dafür wird eine kostenlose und ohne Anmeldung zugängliche Datenquelle benötigt, die Stellenangebote in einem maschinenlesbaren Format bereitstellt. Außerdem muss die Quelle Angaben wie Titel, Standort, Bewerbungslink und Stellenbeschreibung enthalten. Vor allem muss die Datenquelle Werkstudentenstellen enthalten, da diese die Grundlage von Uni2Work bilden.

## Decision

Ich habe mich für den Personio-XML-Feed entschieden, weil er kostenlos und ohne Anmeldung nutzbar ist und alle benötigten Daten liefert. Beim Test am 13.12.2026 habe ich bei 1KOMMA5° 21 Werkstudentenstellen und bei ottonova eine gefunden, während ich bei GitLab über Greenhouse keine gefunden habe. Außerdem nutzen viele deutsche Unternehmen Personio.

Die Entscheidung habe ich getroffen, da ich für den Import zuständig bin. Jake hat am 12.12.2026 bestätigt, dass der Import zu meinem Teil gehört.

Der Nachteil ist, dass nur Stellen von Unternehmen importiert werden können, die Personio nutzen und deren Personio-Firmenname (Slug) bekannt ist.

## Regarded options

| Kriterium | Personio-XML | Greenhouse-JSON | Von Hand eintragen |
|---|---|---|---|
| Kostenlos, ohne Anmeldung | Ja | Ja | Ja |
| Maschinenlesbar | Ja, XML | Ja, JSON | Nein, keine Quelle |
| Enthält Werkstudentenstellen | Ja, 1KOMMA5°: 21, ottonova: 1 | Nein, GitLab: 0 von 229 | Teilweise, nur ausgedachte Testdaten |
| Titel, Ort, Link, Stellentext | Ja | Ja, Text nur mit ?content=true | Ja, alles selbst tippen |
| Passt zu „Firmen haben kein Konto“ | Ja, automatisch | Ja, automatisch | Nein, Team müsste alles abtippen |
| Nachweis | Commit 7ba17c0 | Branch dd-01-greenhouse, Commit 05d5aad | Testdaten in seed.py |