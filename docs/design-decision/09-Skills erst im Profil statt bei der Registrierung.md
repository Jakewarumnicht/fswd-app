## Skills erst im Profil statt bei der Registrierung

### Metadata

- **Date:** 15.12.2026
- **Team:** Uni2Work
- **Lead:** Jonas Fabian Müller
- **Status:** Accepted
- **Implementation branch:** forms.py, app.py

### Problem

Der Match-Score auf /dashboard und /entdecken wird aus den Skills (auf der Website „Schlagwörter“) der Studierenden berechnet. Ohne Skills liegt jeder Match bei 0 %. Deshalb wurden die Skills in der ersten Umsetzung direkt bei der Registrierung unter /register als Checkboxen abgefragt.

Durch die Erweiterung der Testdaten auf 47 Skills und 41 Studiengänge wurde das Registrierungsformular jedoch sehr lang. Zusätzlich war die Logik zum Auswählen und Speichern der Skills doppelt vorhanden: in der Route register und in der Route edit_profile.

Die Registrierung sollte deshalb kurz bleiben, ohne dass die Skills-Logik an zwei Stellen gepflegt werden muss.

### Decision

Die Skills werden nicht mehr bei der Registrierung abgefragt, sondern nur noch unter /profile/edit ausgewählt und gespeichert.

Die Registrierung fragt nur noch E-Mail, Name, Passwort, Studiengang und Semester ab. Das Skills-Feld wurde aus der RegistrationForm entfernt und die Speicherung der Skills aus der Route register gelöscht. Die Auswahl erfolgt ausschließlich über die ProfileForm in edit_profile.

Dadurch ist die Registrierung schnell erledigt und die Skills-Logik ist nur an einer Stelle im Code vorhanden.

### Options

| Option | Vorteile | Nachteile |
|---|---|---|
| Skills bei der Registrierung abfragen | Match-Score direkt nach der ersten Anmeldung aussagekräftig | Sehr langes Formular (47 Checkboxen); Skills-Logik doppelt in register und edit_profile; höheres Fehlerrisiko beim Zusammenführen der Branches |
| Skills nur im Profil unter /profile/edit | Kurze Registrierung; Skills-Logik nur an einer Stelle; weniger Code in register | Direkt nach der Registrierung liegt der Match-Score bei 0 %, bis Skills im Profil gespeichert sind |

Ich habe mich für die Auswahl der Skills im Profil entschieden, da die Registrierung dadurch deutlich kürzer wird und die Skills-Logik nur an einer Stelle gepflegt werden muss.

### Evidence

- Implementation: forms.py, app.py
- Erste Variante mit Skills in der Registrierung: „Added skills checkboxes to RegistrationForm“
- Umstellung auf die Auswahl im Profil: „Removed saving skills from the register route“ und „Removed the skills field from the register form“. Im Diff sind die Zeilen der ersten Variante rot markiert.
- Lokal getestet: Nach der Registrierung ohne Skills zeigt /profile „Schlagwörter“ ohne Auswahl. Nach dem Speichern von Skills unter /profile/edit erscheinen sie im Profil und der Match-Score auf
