# DD-04: Einheitliches Layout und Navigation über zentrale base.html mit Bootstrap

## Metadata

- **Date:** 15.12.2026
- **Team:** Uni2Work
- **Lead:** Jake Schifer
- **Status:** Accepted
- **Implementation branch:** `base.html`

## Problem

Während der parallelen Entwicklung der Features entstanden unterschiedliche Layout-Umsetzungen in den Templates. `dashboard.html` und `entdecken.html` enthielten eigene Sidebar-Blöcke und eigene CSS-Klassen (`u2w-*`), während andere Seiten Standard-Klassen aus Bootstrap 5 verwendeten.

Nach dem Zusammenführen der Branches führte das zu doppelten Sidebars, uneinheitlicher Optik zwischen den Seiten und höherem Pflegeaufwand bei Änderungen an der Navigation.

Die Benutzeroberfläche sollte deshalb im Rahmen von Portfolio C auf eine gemeinsame, konsistente Struktur umgestellt werden.

## Decision

Die gesamte Grundstruktur inklusive Navigation und Erfolgsmeldungen wird zentral in `templates/base.html` umgesetzt und im Layout über Standard-Klassen aus Bootstrap 5 gestaltet (ergänzt durch eine zentrale `static/css/style.css` und optionalen `extra_css`-Block).

Für eingeloggte Studierende (`role.name == 'student'`) blendet `base.html` automatisch eine einheitliche Sidebar mit aktivem Menüpunkt, Namen, Studiengang und Abmelden-Button ein. Auf Login- und Registrierungsseiten bleibt die Sidebar ausgeblendet; für andere eingeloggte Rollen wird ein einfacher Container mit Abmelden-Button angezeigt. Zusätzlich werden Flash-Erfolgsmeldungen zentral als Bootstrap-Alerts ausgegeben. Alle Inhaltsseiten (`dashboard.html`, `entdecken.html`, `login.html` usw.) erben von `base.html` und liefern nur noch ihren jeweiligen `{% block content %}`.

Dadurch sehen alle Features des Teams einheitlich aus und Änderungen an Navigation oder Grundlayout müssen nur an einer Stelle vorgenommen werden.

## Options

| Option | Vorteile | Nachteile |
|---|---|---|
| Eigene Sidebar und Layout-CSS pro Template | Individuelle Gestaltung einzelner Seiten möglich | Doppelter HTML-Code, uneinheitliches Design im Team, fehleranfällig bei Merges |
| Zentrale `base.html` mit Bootstrap-5-Layout | Einheitliche Navigation, Alerts und Optik auf allen Seiten; zentrale Wartung | Gestaltung orientiert sich an den Standard-Komponenten von Bootstrap 5 |

Wir haben uns für die **zentrale `base.html` mit Bootstrap-5-Layout** entschieden, da so alle Features konsistent zusammenwirken und Layout- sowie Navigationsfehler vermieden werden.

## Evidence

- Implementation: `base.html` 
- Die frühere Version enthielt eigene Sidebars und `u2w-*`-Klassen in `dashboard.html` und `entdecken.html`.
- Nach der Zentralisierung in `base.html` wurden die doppelten Layout-Blöcke entfernt und die konsistente Darstellung über `/login`, `/dashboard`, `/entdecken`, `/bookmarks` und `/profile` lokal im Browser getestet.
