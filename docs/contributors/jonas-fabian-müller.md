[← Contributors](README.md)

# Joans Fabian Müller

## Meta-Goals

### Target grade

1,7

### Personal goals

Mein persönliches Ziel ist es, Full-Stack-Entwicklung im Laufe des Projekts genau zu verstehen und praktisch anzuwenden. Ich möchte nachvollziehen können, wie eine vollständige Webanwendung aufgebaut ist und wie Frontend, Backend und Datenbank technisch zusammenspielen. Dafür möchte ich meine Kenntnisse in Python, Flask und Jinja2 sowie im Umgang mit SQLite vertiefen und das, was ich umsetze, anschließend auch erklären können. Außerdem möchte ich im Umgang mit Git und GitHub sicherer werden und den Ablauf von Branches, Commits, Pull Requests und Merges besser verstehen. Im Team möchte ich meine Ideen aktiv einbringen, Verantwortung für meine Aufgaben übernehmen und mit den anderen gemeinsam ein Projekt erfolgreich umsetzen.

---

## Eidesstattliche Erklärung

**[Jonas Fabian Müller, Matrikelnr.:  77206350304]**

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

Ich war verantwortlich für das vertikale Feature **Authentifizierung & Studierendenprofil** (P1). Es umfasst alle drei Ebenen:

* **Daten:** Modelle Role und User in db.py, Beziehungen zu StudyProgram und Skill (n:m über user_skill), Passwort-Hashing, Rollen und Testkonten in seed.py
* **Logik:** Flask-Login (LoginManager, user_loader), Routen /register, /login, /logout, /profile, /profile/edit und /admin/users, eigener Decorator role_required für den Rollen-Check, eigene Fehlerseite bei 403
* **Frontend:** Templates register.html, login.html, profile.html, edit_profile.html, no_access.html und admin_users.html, Abmelde-Bereich und Erfolgsmeldung in base.html

Ohne Konto kommt niemand ins Dashboard. Die Skills im Profil sind die Grundlage für den Match-Score. Der Rollen-Check schützt die Seiten aller Teammitglieder.

### Walkthrough

Voraussetzung: Die App läuft wie in der README beschrieben. Testkonten:

| Rolle | E-Mail | Passwort |
| --- | --- | --- |
| Student | student@test.de | student123 |
| Admin | admin@test.de | admin123 |

#### Ohne Login

http://127.0.0.1:5000/ öffnen. Ohne Login leitet die App automatisch zur Seite **Anmelden** weiter.

/profile direkt aufrufen. Auch hier geht es zur Anmeldung, weil die Seite einen Login voraussetzt.

#### Registrierung

/register öffnen. Das Formular fragt E-Mail, Name, Passwort, Passwort wiederholen, Studiengang und Semester ab.

Eine ungültige E-Mail eingeben (z. B. test@). Es erscheint: „Bitte gib eine gültige E-Mail-Adresse ein.“

Ein Passwort mit weniger als 8 Zeichen eingeben. Das Formular zeigt eine Fehlermeldung.

Die E-Mail student@test.de eingeben. Die App meldet, dass diese E-Mail schon registriert ist.

Das Formular korrekt ausfüllen und auf **Registrieren** klicken. Die App leitet zur Anmeldung weiter und zeigt oben die grüne Meldung „Du bist jetzt registriert! Bitte melde dich an.“ Mit dem ✕ lässt sie sich schließen.

#### Login und Profil

Mit falschem Passwort anmelden. Es erscheint „E-Mail oder Passwort ist falsch.“

Mit dem neuen Konto anmelden. Das Dashboard öffnet sich. Unten in der Sidebar stehen Name, Studiengang und der Button **Abmelden**.

In der Sidebar auf **Mein Profil** klicken. Die Seite zeigt Name, E-Mail, Studiengang, Fachsemester und Schlagwörter (noch keine ausgewählt).

Auf **Profil bearbeiten** klicken. Das Formular ist mit den aktuellen Werten vorausgefüllt. Ein paar Schlagwörter ankreuzen und auf **Änderungen speichern** klicken. Das Profil zeigt jetzt die Schlagwörter, und der Match-Score im Dashboard passt sich an.

Eingeloggt /login oder /register aufrufen. Die App leitet weiter, statt das Formular noch einmal zu zeigen.

#### Rollen-Check

Als Student /admin/users aufrufen. Es erscheint die Seite **Kein Zugriff** (Statuscode 403) mit dem Button **Zur Startseite**.

Auf **Abmelden** klicken.

Als Admin (admin@test.de / admin123) anmelden. Die App öffnet direkt die **Nutzerübersicht** mit Name, E-Mail, Rolle, Studiengang und Semester aller Nutzer.

Als Admin /profile aufrufen. Es erscheint wieder **Kein Zugriff**, weil das Profil nur für Studierende ist.

Oben rechts auf **Abmelden** klicken (der Admin hat keine Sidebar).

### Activities, Proof and Sources

| Activities | Proof, e.g., git commits | Sources used |
| --- | --- | --- |
| Flask-Login als Login-Lösung gewählt und eingebunden | [9beb4b7](https://github.com/Jakewarumnicht/fswd-app/commit/9beb4b75a8af66174ad3deea99e16ea934f4a15d) | Flask-Login Documentation |
| Datenmodell: Role, User, Beziehungen zu Role, StudyProgram und Skill, Tabelle user_skill, Spalten semester und name | [266ca1e](https://github.com/Jakewarumnicht/fswd-app/commit/266ca1ed207312882f7cedc7efcb96cd24f2193c), [7942e73](https://github.com/Jakewarumnicht/fswd-app/commit/7942e732e295012cafa65f66883d073cc0d9b76c), [136c20a](https://github.com/Jakewarumnicht/fswd-app/commit/136c20aa3fc0ded0698858654abc907343f3959e), [51d1169](https://github.com/Jakewarumnicht/fswd-app/commit/51d1169a687e69fc633795dd504b9336e59ab8d4), [421bdb6](https://github.com/Jakewarumnicht/fswd-app/commit/421bdb6ccda16b8c4ddd9ca1e69f45b8a34410e9), [da4ae23](https://github.com/Jakewarumnicht/fswd-app/commit/da4ae236d8304d954f4e04ed1238dab8aefecb92), [90858db](https://github.com/Jakewarumnicht/fswd-app/commit/90858dbb8e1f2dc47e48331bfbbcd4cbe6269f95), [f39f4a1](https://github.com/Jakewarumnicht/fswd-app/commit/f39f4a116b0ba92bae0e33725389482fa7371985), [5f83c2e](https://github.com/Jakewarumnicht/fswd-app/commit/5f83c2e41861885b73414bffa74db84e4c0cf0b5) | Kurs: SQLAlchemy, Kap. 5; SQLAlchemy Documentation (Relationships) |
| Passwörter nur als Hash speichern und prüfen | [d7344a9](https://github.com/Jakewarumnicht/fswd-app/commit/d7344a9a25ac67f7b9d3f74e61b08b655f0b4ce0), [fc7c133](https://github.com/Jakewarumnicht/fswd-app/commit/fc7c133816011b53589bd04d73308d2b6d377376) | Werkzeug Documentation (Security Helpers) |
| Flask-Login eingerichtet | [43a0685](https://github.com/Jakewarumnicht/fswd-app/commit/43a06850ff72819a794e5762544ed28a786e1b3f), [d45febe](https://github.com/Jakewarumnicht/fswd-app/commit/d45febe592c7af63d98bbe88b4189cc45db16ec8) | Flask-Login Documentation; GitHub: [shihanng/flask-login-example](https://github.com/shihanng/flask-login-example) [AI-03] |
| Formulare für Registrierung, Login und Profil | [ee3ab3e](https://github.com/Jakewarumnicht/fswd-app/commit/ee3ab3e96bd1d2aa16204a495e71685e39764cd1), [b13762b](https://github.com/Jakewarumnicht/fswd-app/commit/b13762b93eb99b5b93071ce9e5217a4997a4cd71), [afc8ebc](https://github.com/Jakewarumnicht/fswd-app/commit/afc8ebcd1308c74f126a9b29fca84d39c7f642f9), [63d185c](https://github.com/Jakewarumnicht/fswd-app/commit/63d185ca2d7f5bbc4c0c8d82ad676d065af828ab), [ea19ac9](https://github.com/Jakewarumnicht/fswd-app/commit/ea19ac94dc6652d830e32cab4150a6e4f901673f), [788de9d](https://github.com/Jakewarumnicht/fswd-app/commit/788de9d1866338e1e6a27a34101861c2a7dc8647), [1965e30](https://github.com/Jakewarumnicht/fswd-app/commit/1965e30436bd3dc58bd415f843e7b7a525f5dc50), [40bb7db](https://github.com/Jakewarumnicht/fswd-app/commit/40bb7db2fb73f6a4774c037129d6d2be6aee6cd8) | Kurs: User Interfaces, Kap. 2; WTForms Documentation; Flask-WTF Documentation |
| Registrierung mit E-Mail-Prüfung, Name und Weiterleitung für Eingeloggte | [a079fae](https://github.com/Jakewarumnicht/fswd-app/commit/a079fae84784b530c7cb998f45ba843cc481a5d7), [73d52a4](https://github.com/Jakewarumnicht/fswd-app/commit/73d52a40d1ecfc0e83c502d024a718af74b70bb1), [8f192ac](https://github.com/Jakewarumnicht/fswd-app/commit/8f192ac4e2ebaeb08d3662fcddb938c73f11010f), [ab63b0f](https://github.com/Jakewarumnicht/fswd-app/commit/ab63b0f11c0faa6a3add12c3838fc74507840560), [462c5ff](https://github.com/Jakewarumnicht/fswd-app/commit/462c5ff49f9a9e612594c15b72fedf722e598f6a), [c63729e](https://github.com/Jakewarumnicht/fswd-app/commit/c63729e7db54315355e6f665fe91309578f22655) | Kurs: Flask routing + requests, Kap. 6.2; Kurs: SQLAlchemy, Kap. 7 |
| Skills von der Registrierung ins Profil verschoben (DD-01) | [6fb7154](https://github.com/Jakewarumnicht/fswd-app/commit/6fb7154c7e913ab421aa71119878214cbeabb945), [84fb28d](https://github.com/Jakewarumnicht/fswd-app/commit/84fb28db3c495fce5aa91ecad5918d57fe04b796) | siehe DD-01 |
| Erfolgsmeldung nach der Registrierung ohne JavaScript | [daf14b5](https://github.com/Jakewarumnicht/fswd-app/commit/daf14b5f42f5c8422f6274c00bd3f2311a0bb0d6), [b106bdb](https://github.com/Jakewarumnicht/fswd-app/commit/b106bdb5395d6b8a8c89c4e150a75d4c63a09471) | Flask Documentation (Message Flashing); Bootstrap Documentation (Alerts); Kurs: User Interfaces, Kap. 3.1; GitHub: [helloflask/bootstrap-flask](https://github.com/helloflask/bootstrap-flask) [AI-07] |
| Login und Logout | [a6cf95c](https://github.com/Jakewarumnicht/fswd-app/commit/a6cf95c18b66ae8dfa5a64ed3794639d64244764), [4ac076c](https://github.com/Jakewarumnicht/fswd-app/commit/4ac076c1f856eef9644e0f1bd96af5fc137dbfe8), [a873e3f](https://github.com/Jakewarumnicht/fswd-app/commit/a873e3fc9533d5e3ffc101e1f870d08451f08bab), [6ad570d](https://github.com/Jakewarumnicht/fswd-app/commit/6ad570d34f4c64e180a746e6d412048aae360060) | Flask-Login Documentation; Kurs: Flask routing + requests, Kap. 5.2 |
| Rollen-Check als Decorator role_required (DD-02) | [1f9410e](https://github.com/Jakewarumnicht/fswd-app/commit/1f9410e07a64c457b83cb6235f183b6c05523928) | Flask Documentation (View Decorators); Kurs: Flask routing + requests, Kap. 5.1 |
| Eigene Seite „Kein Zugriff“ bei 403 | [1979b49](https://github.com/Jakewarumnicht/fswd-app/commit/1979b49502184c50163bc04cb427539369b7e727), [09838e3](https://github.com/Jakewarumnicht/fswd-app/commit/09838e3eb6107ea3e90286f24f30d5e2bc70604f) | Kurs: Flask routing + requests, Kap. 8; Flask Documentation (Handling Application Errors) |
| Profil ansehen und bearbeiten | [d415411](https://github.com/Jakewarumnicht/fswd-app/commit/d4154115f179253a8408beb196978c9bb632c2c6), [ceac468](https://github.com/Jakewarumnicht/fswd-app/commit/ceac4681b04dac87265ddfdd606b3ba14edc9a75), [ed0fb8b](https://github.com/Jakewarumnicht/fswd-app/commit/ed0fb8bed1432375a18e05686ef2c36d7371f529), [fd79456](https://github.com/Jakewarumnicht/fswd-app/commit/fd7945630506d2c9eecb893514b42a17a1e9f991), [160ef89](https://github.com/Jakewarumnicht/fswd-app/commit/160ef899d5b0012010efab7ccc91dd19158f1ae7), [93a23ef](https://github.com/Jakewarumnicht/fswd-app/commit/93a23efa0b9fec2046923f67b89004327e12ebaa) | Kurs: User Interfaces, Kap. 2.3; Jinja Documentation (Templates) |
| Abmelden in der Sidebar mit Name und Studiengang | [0fcd997](https://github.com/Jakewarumnicht/fswd-app/commit/0fcd997d3184cdbace51efc0e5f2bfdb1a8d9a32) | Bootstrap Documentation (Buttons) |
| Admin-Nutzerübersicht, Weiterleitung nach dem Login und Abmelden für den Admin | [f734710](https://github.com/Jakewarumnicht/fswd-app/commit/f73471068ed9db38bc708ec901f0ba34ba8381ee), [b24b9c2](https://github.com/Jakewarumnicht/fswd-app/commit/b24b9c23cd6aeb0e8fec097a44f720f35c68eb99), [75c0282](https://github.com/Jakewarumnicht/fswd-app/commit/75c0282788068da75025e0a5765275c5c90fe6af), [b301ef5](https://github.com/Jakewarumnicht/fswd-app/commit/b301ef52148414f836598f24bd1b91e5f3bebcda) | Bootstrap Documentation (Tables) |
| Testdaten: Rollen, Studiengänge und Testkonten | [adcfab5](https://github.com/Jakewarumnicht/fswd-app/commit/adcfab5c532e164e32d33e2539ee6bac3d5e37e4), [6ef070c](https://github.com/Jakewarumnicht/fswd-app/commit/6ef070c5dcbb4433fb0ba143ae3a12e0674a1887) | Kurs: SQLAlchemy, Kap. 6 |
| Gemeinsame CSS-Datei angelegt und eingebunden | [6843b45](https://github.com/Jakewarumnicht/fswd-app/commit/6843b45ed1b2c20c09e7258709ffdefc347f7bb1), [375bc3a](https://github.com/Jakewarumnicht/fswd-app/commit/375bc3a23636694f051705b4eb117ba2b4e0e83b), [b37f680](https://github.com/Jakewarumnicht/fswd-app/commit/b37f6803d7d6c5ff7eebe4fce9dc49e8dd7c1d99) | Kurs: HTML + CSS; Bootstrap Documentation |
| Integration: Branches von Jake, Hiran und Sibel gemergt, Konflikte gelöst, Pull Request #7 | [1ef2375](https://github.com/Jakewarumnicht/fswd-app/commit/1ef23755c6ca2c2cc2ee51077dc40484253791d0), [aec57c1](https://github.com/Jakewarumnicht/fswd-app/commit/aec57c194b996ca22297a051f7bb62c270256d91), [06e0a19](https://github.com/Jakewarumnicht/fswd-app/commit/06e0a19b9093103c27c29e5b465f06528ccc5720), [f13e873](https://github.com/Jakewarumnicht/fswd-app/commit/f13e8730042e483da2b49486b8c2fa8bfea9c66a), [7daf583](https://github.com/Jakewarumnicht/fswd-app/commit/7daf58364cbcf4d769d274a642d27099f995f2c4) | Kurs: Git + GitHub; VS Code Documentation (Source Control) |

## Portfolio Ownership

I owned Portfolio A in our 4-person team.

| Portfolio Task | Proof |
| --- | --- |
| **Discovery Process** | |
| Maintain discovery evidence | 17.10. und 26.10.: Gruppenaufgabe zum 03.11. im Repo dokumentiert: [7058172](https://github.com/Jakewarumnicht/fswd-app/commit/70581728e1fca59d81f0ffe58f154f613f4c6d04), [a1572db](https://github.com/Jakewarumnicht/fswd-app/commit/a1572dbc0450e6dbe82334c534ef1b6a2bfecab3), [b94904a](https://github.com/Jakewarumnicht/fswd-app/commit/b94904a2a985d0a507d9ee98193971b9af832bad), [74869d3](https://github.com/Jakewarumnicht/fswd-app/commit/74869d3d10f8bfb1760ab19e7aa0b6d8d1b82a39), [e17ec12](https://github.com/Jakewarumnicht/fswd-app/commit/e17ec126bdddbca6482e198dabb73e1be7fe9e2a), [2d0b142](https://github.com/Jakewarumnicht/fswd-app/commit/2d0b1428f2f302df51c6a63a3866817dbd2b48d8), [7adc2df](https://github.com/Jakewarumnicht/fswd-app/commit/7adc2dfbf1d63d90c80200ab408b1c83a5d0d3a6), [3ae4c18](https://github.com/Jakewarumnicht/fswd-app/commit/3ae4c18ee856512a13bfb5fab0ef959b95f891b3), [6593cad](https://github.com/Jakewarumnicht/fswd-app/commit/6593cadec52f975dab6b5a35d16626426c517529) |
| Maintain discovery evidence | 10.11.: Ergebnisse der Discovery in der Value Proposition festgehalten (Probleme von Unternehmen und Studierenden, Lösung, Happy Paths): [92948a7](https://github.com/Jakewarumnicht/fswd-app/commit/92948a7a97bce5d0823131b9b0423ca85dc94d27), [45e4650](https://github.com/Jakewarumnicht/fswd-app/commit/45e4650257faea7882a8b7a8049aedf3664b9be9), [e3659a1](https://github.com/Jakewarumnicht/fswd-app/commit/e3659a1f1da80638c3f1ca1c7762e6929b3cbb24), [bfa8941](https://github.com/Jakewarumnicht/fswd-app/commit/bfa8941310378ba2df5815628b6b3b53482a3a7c), [eae810e](https://github.com/Jakewarumnicht/fswd-app/commit/eae810e5dc3c1178f9f27a01a89878777ddad85f), [ee724fc](https://github.com/Jakewarumnicht/fswd-app/commit/ee724fcf4c143732bfea28fa7ee89cdb70efae01), [daa8f23](https://github.com/Jakewarumnicht/fswd-app/commit/daa8f238f3866f594269f9173fd30395e7b82785), [8ac2d1d](https://github.com/Jakewarumnicht/fswd-app/commit/8ac2d1d0685fcf3afabf76510d8a46e11bc208b0), [160a030](https://github.com/Jakewarumnicht/fswd-app/commit/160a030a062a8044407a6a789a27562847bc0965), [a58bb74](https://github.com/Jakewarumnicht/fswd-app/commit/a58bb745e9a671d253b5a947cdce97d559fe51e7), [7d87071](https://github.com/Jakewarumnicht/fswd-app/commit/7d87071dc7645bffa14de5b77392314cbd2bca13), [97485e2](https://github.com/Jakewarumnicht/fswd-app/commit/97485e2921cfac3e7f692d9e7a49698b18171dd8), [fb27e61](https://github.com/Jakewarumnicht/fswd-app/commit/fb27e619df9878436910db1d44739fb527841201), [675656f](https://github.com/Jakewarumnicht/fswd-app/commit/675656fbce02e58b4a5bad53272903402f16d281), [6013ec3](https://github.com/Jakewarumnicht/fswd-app/commit/6013ec33a59d390e2067f832abd40ea731a5fc99), [aee7cab](https://github.com/Jakewarumnicht/fswd-app/commit/aee7cab176b6892dccef3164e24936e2a2e87371) |
| Identify discovery gaps | Widerspruch zwischen Value Proposition (Unternehmen haben kein Konto) und erster Feature-Aufteilung (eigene Rolle „company“) erkannt. Umgesetzt wurden deshalb nur die Rollen student und admin: [adcfab5](https://github.com/Jakewarumnicht/fswd-app/commit/adcfab5c532e164e32d33e2539ee6bac3d5e37e4) |
| **API** | |
| Define the API purpose | In der Value Proposition festgelegt: Die API holt Informationen zum Unternehmen und zu seinen Werkstudentenstellen (Titel, Beschreibung, Link) von der Unternehmenswebsite, das Unternehmen braucht kein Konto. Nachweis: dieselben Commits vom 10.11., z. B. [92948a7](https://github.com/Jakewarumnicht/fswd-app/commit/92948a7a97bce5d0823131b9b0423ca85dc94d27), [45e4650](https://github.com/Jakewarumnicht/fswd-app/commit/45e4650257faea7882a8b7a8049aedf3664b9be9), [e3659a1](https://github.com/Jakewarumnicht/fswd-app/commit/e3659a1f1da80638c3f1ca1c7762e6929b3cbb24) |
| Integrate API behavior | Hirans API-Branch feature/company-api mit Login und Rollen zusammengeführt und Konflikte gelöst, später mit main abgeglichen: [c1ef6c3](https://github.com/Jakewarumnicht/fswd-app/commit/c1ef6c3f853d240df546fe92b66475fd0f0c24b2), [88242e3](https://github.com/Jakewarumnicht/fswd-app/commit/88242e3c3cfb1c7c65af5ad39f6fb2556d8e6e6d), [d551579](https://github.com/Jakewarumnicht/fswd-app/commit/d55157991b6f24548e4addba62598ce4f63919f8) |

### Arbeitstagebuch

| Datum | Tätigkeit | Nachweis |
| --- | --- | --- |
| 17.10.2026 | Gruppenaufgabe zum 03.11. begonnen | [7058172](https://github.com/Jakewarumnicht/fswd-app/commit/70581728e1fca59d81f0ffe58f154f613f4c6d04), [a1572db](https://github.com/Jakewarumnicht/fswd-app/commit/a1572dbc0450e6dbe82334c534ef1b6a2bfecab3) |
| 26.10.2026 | Gruppenaufgabe zum 03.11. weiter bearbeitet | [b94904a](https://github.com/Jakewarumnicht/fswd-app/commit/b94904a2a985d0a507d9ee98193971b9af832bad), [74869d3](https://github.com/Jakewarumnicht/fswd-app/commit/74869d3d10f8bfb1760ab19e7aa0b6d8d1b82a39), [e17ec12](https://github.com/Jakewarumnicht/fswd-app/commit/e17ec126bdddbca6482e198dabb73e1be7fe9e2a), [2d0b142](https://github.com/Jakewarumnicht/fswd-app/commit/2d0b1428f2f302df51c6a63a3866817dbd2b48d8), [7adc2df](https://github.com/Jakewarumnicht/fswd-app/commit/7adc2dfbf1d63d90c80200ab408b1c83a5d0d3a6), [3ae4c18](https://github.com/Jakewarumnicht/fswd-app/commit/3ae4c18ee856512a13bfb5fab0ef959b95f891b3), [6593cad](https://github.com/Jakewarumnicht/fswd-app/commit/6593cadec52f975dab6b5a35d16626426c517529) |
| 29.10.2026 | Eigene Contributor-Seite angelegt | [185ce2e](https://github.com/Jakewarumnicht/fswd-app/commit/185ce2ed0472c9f26c3b1b24a12be4e20a934039) |
| 09.11.2026 | Contributor-Seite ergänzt | [bcd0824](https://github.com/Jakewarumnicht/fswd-app/commit/bcd082444b57d2a4a27d0656ee403205078c5525) |
| 10.11.2026 | Value Proposition mitgeschrieben | [92948a7](https://github.com/Jakewarumnicht/fswd-app/commit/92948a7a97bce5d0823131b9b0423ca85dc94d27), [45e4650](https://github.com/Jakewarumnicht/fswd-app/commit/45e4650257faea7882a8b7a8049aedf3664b9be9), [e3659a1](https://github.com/Jakewarumnicht/fswd-app/commit/e3659a1f1da80638c3f1ca1c7762e6929b3cbb24), [bfa8941](https://github.com/Jakewarumnicht/fswd-app/commit/bfa8941310378ba2df5815628b6b3b53482a3a7c), [eae810e](https://github.com/Jakewarumnicht/fswd-app/commit/eae810e5dc3c1178f9f27a01a89878777ddad85f), [ee724fc](https://github.com/Jakewarumnicht/fswd-app/commit/ee724fcf4c143732bfea28fa7ee89cdb70efae01), [daa8f23](https://github.com/Jakewarumnicht/fswd-app/commit/daa8f238f3866f594269f9173fd30395e7b82785), [8ac2d1d](https://github.com/Jakewarumnicht/fswd-app/commit/8ac2d1d0685fcf3afabf76510d8a46e11bc208b0), [160a030](https://github.com/Jakewarumnicht/fswd-app/commit/160a030a062a8044407a6a789a27562847bc0965), [a58bb74](https://github.com/Jakewarumnicht/fswd-app/commit/a58bb745e9a671d253b5a947cdce97d559fe51e7), [7d87071](https://github.com/Jakewarumnicht/fswd-app/commit/7d87071dc7645bffa14de5b77392314cbd2bca13), [97485e2](https://github.com/Jakewarumnicht/fswd-app/commit/97485e2921cfac3e7f692d9e7a49698b18171dd8), [fb27e61](https://github.com/Jakewarumnicht/fswd-app/commit/fb27e619df9878436910db1d44739fb527841201), [675656f](https://github.com/Jakewarumnicht/fswd-app/commit/675656fbce02e58b4a5bad53272903402f16d281), [6013ec3](https://github.com/Jakewarumnicht/fswd-app/commit/6013ec33a59d390e2067f832abd40ea731a5fc99), [aee7cab](https://github.com/Jakewarumnicht/fswd-app/commit/aee7cab176b6892dccef3164e24936e2a2e87371) |
| 12.12.2026 | Einarbeitung: Kursmaterial zu Flask, SQLAlchemy und WTForms; Planung von Datenmodell, Routen und Templates | – |
| 12.12.2026 | Flask-Login in requirements.txt aufgenommen | [9beb4b7](https://github.com/Jakewarumnicht/fswd-app/commit/9beb4b75a8af66174ad3deea99e16ea934f4a15d) |
| 12.12.2026 | Jakes Branch übernommen, Grundlage für das User-Modell, Modell Role | [266ca1e](https://github.com/Jakewarumnicht/fswd-app/commit/266ca1ed207312882f7cedc7efcb96cd24f2193c), [7942e73](https://github.com/Jakewarumnicht/fswd-app/commit/7942e732e295012cafa65f66883d073cc0d9b76c) |
| 13.12.2026 | Modell User, Beziehungen, Tabelle user_skill, Passwort setzen | [136c20a](https://github.com/Jakewarumnicht/fswd-app/commit/136c20aa3fc0ded0698858654abc907343f3959e) bis [d7344a9](https://github.com/Jakewarumnicht/fswd-app/commit/d7344a9a25ac67f7b9d3f74e61b08b655f0b4ce0) |
| 14.12.2026 | Passwort prüfen, Flask-Login, Formulare, Logout, role_required, Registrierung, Login, Profil, Merges mit Jake, Hiran und Sibel, Testdaten, gemeinsames CSS | [fc7c133](https://github.com/Jakewarumnicht/fswd-app/commit/fc7c133816011b53589bd04d73308d2b6d377376) bis [375bc3a](https://github.com/Jakewarumnicht/fswd-app/commit/375bc3a23636694f051705b4eb117ba2b4e0e83b) |
| 15.12.2026 | Name, E-Mail-Prüfung, Skills ins Profil verschoben, Pull Request #7, Weiterleitung, Kein-Zugriff-Seite, Erfolgsmeldung, Admin-Übersicht, Abmelden, Merges aller Branches, letzter Test | [5f83c2e](https://github.com/Jakewarumnicht/fswd-app/commit/5f83c2e41861885b73414bffa74db84e4c0cf0b5) bis [7daf583](https://github.com/Jakewarumnicht/fswd-app/commit/7daf58364cbcf4d769d274a642d27099f995f2c4) |

## 2 Design Decisions that I led

* Skills erst im Profil statt bei der Registrierung
* Rollen-Check als eigener Decorator role_required

## AI Directory

| # | AI-Tool & URL | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| --- | --- | --- | --- | --- |
| 01 | Claude (Chat)<br>[claude.ai](https://claude.ai) | Konzepte von SQLAlchemy-Beziehungen und Datenmodellen verstehen | db.py (Role, User, Beziehungen, user_skill, name) | **Prompt (sinngemäß):** „Erkläre mir das Konzept von 1:n- und m:n-Beziehungen in SQLAlchemy im Vergleich zu Java und klassischem SQL.“<br>**Vorgehen:** Grundlagen verstanden, eigenes ER-Diagramm selbstständig in Code übersetzt und geprüft. |
| 02 | Claude (Chat)<br>[claude.ai](https://claude.ai) | Funktionsweise von Passwort-Hashing lernen | db.py (set_password, check_password) | **Prompt (sinngemäß):** „Warum speichert man Passwörter nicht im Klartext und wie funktioniert Hashing mit Werkzeug?“<br>**Vorgehen:** Sicherheitskonzept nachvollzogen und Methoden eigenständig implementiert. |
| 03 | Claude (Chat)<br>[claude.ai](https://claude.ai) | Session-Management und Flask-Login verstehen sowie nach Beispiel-Repositories suchen | app.py (LoginManager, user_loader, /logout) | **Prompt (sinngemäß):** „Was genau macht der user_loader bei Flask-Login und nach welchen Begriffen sollte ich auf GitHub suchen, um gute Erklärungen zu Session-Handling zu finden?“<br>**Vorgehen:** Offizielle Doku und gefundenes GitHub-Beispiel ([shihanng/flask-login-example](https://github.com/shihanng/flask-login-example)) gelesen, Logik selbst eingebaut. |
| 04 | Claude (Chat)<br>[claude.ai](https://claude.ai) | Validierung und Feldtypen in Flask-WTF verstehen | forms.py (RegistrationForm, LoginForm, ProfileForm), requirements.txt | **Prompt (sinngemäß):** „Wie unterscheidet sich SelectMultipleField von Checkboxen in WTForms und wie funktionieren Validatoren?“<br>**Vorgehen:** Funktionsweise der Widgets verstanden und Formulare selbst aufgebaut. |
| 05 | Claude (Chat)<br>[claude.ai](https://claude.ai) | Ablauf von HTTP-Requests (GET/POST) und Post/Redirect/Get-Muster lernen | app.py (register, login, profile, edit_profile), register.html, login.html, profile.html, edit_profile.html | **Prompt (sinngemäß):** „Warum nutzt man nach einem erfolgreichen POST-Request einen Redirect und welche Vor- und Nachteile hat es aus UX-Sicht, Skills direkt bei der Registrierung abzufragen?“<br>**Vorgehen:** Fachliche Argumente für Design Decision (DD-01) gesammelt, Routen und Templates komplett selbst geschrieben. |
| 06 | Claude (Chat)<br>[claude.ai](https://claude.ai) | Konzept von Python-Dekoratoren und HTTP-Statuscodes (401 vs. 403) klären | app.py (role_required, errorhandler 403), no_access.html | **Prompt (sinngemäß):** „Wie funktionieren eigene Dekoratoren in Python und wann nutzt man HTTP 401 statt 403?“<br>**Vorgehen:** Unterschied für DD-02 nachvollzogen und eigene Prüflogik sowie Fehlerseite programmiert. |
| 07 | Claude (Chat)<br>[claude.ai](https://claude.ai) | Funktionsweise von Flask flash() und Suche nach guten Git-Beispielen für Bootstrap-Alerts | app.py (admin_users, index), admin_users.html, base.html | **Prompt (sinngemäß):** „Wie funktioniert Message Flashing in Flask ohne JavaScript? Zeige mir Suchbegriffe für GitHub-Projekte, in denen Flash-Messages sauber mit Bootstrap umgesetzt sind.“<br>**Vorgehen:** Prinzip anhand des gefundenen GitHub-Beispiels ([helloflask/bootstrap-flask](https://github.com/helloflask/bootstrap-flask)) verstanden und selbst integriert. |
| 08 | Claude (Chat)<br>[claude.ai](https://claude.ai) | Konzepte für Datenbank-Seeding und Idempotenz verstehen | seed.py | **Prompt (sinngemäß):** „Was bedeutet Idempotenz bei einem Seed-Skript, damit Testdaten nicht doppelt angelegt werden?“<br>**Vorgehen:** Logik für Prüfungen vor dem Einfügen verstanden und Testdaten für Rollen und Studiengänge selbst geschrieben. |
| 09 | Claude (Chat)<br>[claude.ai](https://claude.ai) | Einbindung statischer Dateien in Flask und Strategien zur Vermeidung von CSS-Konflikten | static/css/style.css, base.html | **Prompt (sinngemäß):** „Wie verlinkt Flask statische CSS-Dateien über url_for und wie strukturiert man CSS im Team, um Überschneidungen zu vermeiden?“<br>**Vorgehen:** Best Practices für Teamarbeit besprochen und CSS-Datei eigenständig angelegt. |
| 10 | Claude (Chat)<br>[claude.ai](https://claude.ai) | Fehlermeldungen und Git-Merge-Konflikte verstehen | app.py, db.py, forms.py, base.html, entdecken.html, profile.html | **Prompt (sinngemäß):** „Was bedeuten die Optionen ‚Accept Current‘ und ‚Accept Incoming‘ in VS Code genau und warum tritt dieser Traceback nach dem Merge auf?“<br>**Vorgehen:** Konfliktmarker und Fehlerursachen erklären lassen, alle Konflikte und Bugs anschließend eigenständig in VS Code behoben. |

## Quellen aus Git/GitHub

Diese GitHub-Repositories habe ich mithilfe der KI gesucht, gelesen und als Vorlage zum Verstehen genutzt. Den Code habe ich selbst geschrieben.

| AI-Nr. | Repository | Gefunden über | Verwendet für | Eingearbeitet in |
| --- | --- | --- | --- | --- |
| 03 | [shihanng/flask-login-example](https://github.com/shihanng/flask-login-example) | KI-Suche (Claude, Eintrag 03) | Beispiel für Session-Handling mit Flask-Login (LoginManager, Login-Status in der Session) | app.py (LoginManager, user_loader, /logout) |
| 07 | [helloflask/bootstrap-flask](https://github.com/helloflask/bootstrap-flask) | KI-Suche (Claude, Eintrag 07) | Flash-Messages als Bootstrap-Alerts, schließbar ohne eigenes JavaScript | app.py (admin_users, index), admin_users.html, base.html |
