## Rollen-Check als eigener Decorator role_required

### Metadata

- **Date:** 14.12.2026
- **Team:** Uni2Work
- **Lead:** Jonas Fabian Müller
- **Status:** Accepted
- **Implementation branch:** app.py

### Problem

Die Anwendung hat die Rollen student und admin. Bestimmte Seiten dürfen nur von einer Rolle aufgerufen werden: /profile, /profile/edit und /dashboard nur von Studierenden, /admin/users nur vom Admin.

Flask-Login stellt mit @login_required nur die Prüfung bereit, ob jemand eingeloggt ist (Authentifizierung). Welche Rolle die Person hat (Autorisierung), wird dabei nicht geprüft.

Da mehrere Teammitglieder geschützte Routen bauen, wurde eine Rollenprüfung benötigt, die überall gleich funktioniert und bei falscher Rolle eine einheitliche Fehlerseite anzeigt.

### Decision

Die Rollenprüfung wird als eigener Decorator role_required(role_name) in app.py umgesetzt.

Der Decorator prüft current_user.role.name und bricht bei falscher Rolle mit abort(403) ab. Ein zentraler @app.errorhandler(403) zeigt dann die Seite no_access.html („Kein Zugriff“), der Statuscode bleibt 403. In jeder geschützten Route steht nur eine zusätzliche Zeile unter @login_required, zum Beispiel @role_required('student').

Dadurch ist die Regel nur an einer Stelle definiert und kann vom ganzen Team wiederverwendet werden.

### Options

| Option | Vorteile | Nachteile |
|---|---|---|
| if-Abfrage der Rolle in jeder Route | Einfach zu verstehen, keine zusätzliche Funktion nötig | Gleiche Prüfung in jeder Route doppelt; Änderungen müssen überall einzeln gemacht werden; Prüfung kann leicht vergessen werden |
| Eigener Decorator role_required | Eine Zeile pro Route; Regel an einer Stelle; direkt über der Funktion sichtbar, wer die Seite öffnen darf; vom ganzen Team nutzbar | Decorator (Funktion in Funktion, functools.wraps) ist schwerer zu verstehen als eine einfache if-Abfrage |

Ich habe mich für den eigenen Decorator entschieden, da die Rollenprüfung so einheitlich in allen Routen funktioniert und nur an einer Stelle gepflegt werden muss.

### Evidence

- Implementation: app.py
- Decorator: „Added role_required decorator to app.py“
- Fehlerseite: „Added no access page for users without permission“ und „Showed no access page when a user has no permission“
- Wiederverwendung: „Added profile route to app.py“, „Added edit profile route to app.py“, „Added admin page with all users“ sowie /dashboard von Jake.
- Lokal getestet: Als Student führt /admin/users zur Seite „Kein Zugriff“, als Admin führt /profile ebenfalls zur Seite „Kein Zugriff“.
