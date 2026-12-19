# UI-Konzept
Desktop-orientierte responsive Browser-App, klare visuelle Hierarchie, Light/Dark, zugängliche Kontraste, Status zusätzlich als Text. Keine Kopie einer bestehenden proprietären UI. Sidebar: Overview, Projects, Tickets, Sessions, Health, Settings. Header: globale Pause, Service-Status, lokale Uhrzeit; echte Verbindungs-/Sync-Fehler statt kosmetischer Erfolgsmeldungen.

## Dashboard
- KPI: Agenten aktiv, Ready ausführbar, wartend/blocked, Human Review.
- Projektkarten mit Connector, Repo/Branch, Status, aktuellem Ticket, Agentenrolle, Review-Runde, nächstem Retry, letzter vollständiger Sync.
- Activity Timeline mit Link zum Ticket/Run; aus Events, nicht KI-Zusammenfassung.
- Blockierungen und Limitursachen oben sichtbar; globale Pause verhindert neue Claims und Stages.

## Projekt-Wizard
1. Connector GitHub Projects oder Jira wählen; Credentials sicher referenzieren, read-only Verbindung prüfen.
2. Owner/Board/Projekt und zugeordnetes Issue-Repository auswählen; lokales Git-Repo und Zielbranch wählen. Discovery und Gültigkeit; bei Jira das Repo ausdrücklich separat.
3. Sieben Status-IDs mappen (Open/Ready/Implementation/Agent Review/Human Review/Done/Blocked); doppelte Zuordnung oder nicht verfügbare Transition verhindern Aktivierung.
4. Provider/Model/Reasoning/Timeout/Fallback je implement/review/fix; globale Defaults anzeigen, lokale erlaubte Overrides konfigurieren.
5. Verification-Profile (Setup/Check, timeout, cwd, executable argv), Brain-Kontextgrenzen, Auto-Push und Repo-Isolation; vorhandene CLI-Konfiguration und C01-Risikohinweis; keine Ticket-Shell.
6. Read-only Doctor, Beispielticket + effektive Konfiguration, Status-/Permission-Preview, explizite Aktivierung; vor echtem produktivem Betrieb kontrollierter Sandbox-Schreibtest.

## Tickets
Filter Projekt/Phase/Blocker/Priorität, Liste und optionales read-only Kanban mit Verweis aufs führende Board. Keine Drag-and-drop Statusänderung, kein Human-Abnahme-Button. Details: Titel/Key/Board-Link, Issue-Revision diff, Schemafehler, Dependencies/Bug-Links, Pipeline, effektive Einstellung samt Quelle, base/candidate/integrated SHA, verfügbarer Teststand samt Toolchain/Startanweisung, Prüfresultate, aktuelle Blocker getrennt von historischen Findings, Limitationen, Sync-/Push-Zustand, Wartezeiten. Aktionen: Retry/Recover/Cancel abhängig vom State, Dependency-Widerruf/Wiederfreigabe mit Grund, Pause/Resume Projekt, Doctor; bei Aktion technische Folgen bestätigen. Kein stilles Re-run von bereits integrierten Tickets. Issue-Template kopieren.

## Sessions
Linke Liste pro Run und Rolle: Implementation #1, Review 1 #1, Fix 1 #1, Review 2 #1 etc.; selbst Fallback/Retry eigene Invocation. Rechts read-only Dialog: System- und Userprompt (tatsächlich übergebene CLI-Eingaben, Rohaufzeichnung getrennt; redigierte Stellen markiert), vom CLI exponierte Nachrichten, Tool-Aktivitäten, strukturierter Abschluss, Error/Exit, Provider, Modell (configured vs observed), Tokenfelder nur falls geliefert; keine behaupteten tatsächlichen Kosten aus Tokenzahl. Live-Stream SSE mit Replay ab sequence, Reconnect keine Duplikate. Bei nicht unterstützter Streaming-Ausgabe ehrlich kennzeichnen. Kein Chat-Eingabefeld; verborgene Gedankengänge nicht verfügbar. Raw-Log/individueller redigierter Export, lange Events einklappbar.

## Health/Settings
CLI-Version/Auth/Capability, Git, Repo-Locks, Worktrees, disk, DB, Schema, Board/Pagination/Mapping, Check-Profile. PASS/WARN/ERROR und errors-only Filter; Doctor ohne Schreiboperationen oder Agentenausführung. Provider-Limits und Pause separat; Konfigurationsrevisionen und Herkunft; Secret-Werte maskiert. Systemeinstellungen: Port, Polling, Backoff, globale/provider Slots, Retention, Backup. Manueller Start/Stop; UI schließen beendet Dienst nicht.

Aktueller Blocker aus runs.current_blocker_id → blockers; Run, Stage, Versuch, SHA und Evidenz, keine alten Findings als aktuelle Ursache. Unklarer Ausgang und pausiertes Publish getrennt anzeigen. Globale/projektweise Pause und Resume über versionierte Backend-Befehle. Geschützter Test-SHA für Original und nach Bugfix, Benutzercheckout separat. Authentifizierter SSE/Export; langsamer Client reconnect statt unbounded Queue; Speicherwarnung vor Verlust von Pflichtartefakten.

## Transparenz v0.3
Ticketansicht: technischer Run (immutable Abschluss/SHA) getrennt von aktueller Abnahmeepisode, Test-SHA, Manifest und Bug-Link-/Actor-Konflikten. Alte Abnahmen als Historie, keine UI-Abnahme. Health: Process-Guard für Provider und Verification, Lease, Timer/Deadline, aktuelles Intent (prepared/revoked/dispatching/unknown), Push-Aktionsnachweis vs Remote-Ziel. Gesonderte auditierte Base-Adoption mit SHA-Vorschau nur im pausierten und abgeglichenen Projekt. Restore zeigt Bundle-Integrität und fehlende Objekt-Evidenz. UI erfindet keine Erfolgsmeldung.

V0.4: Wizard/Doctor zeigt wirksame Pflichtchecks und verweigert Aktivierung bei leerer Menge, Auto-Push-CAS-Nachweis pro Remote, freigegebenen Validator-Release samt Drift. Ticketansicht trennt Marker/Transition/DB-Finalisierung, Abnahmegraph-Konflikt und technische Recovery. Aktionsdiagnose zeigt Owner und Deadline; kein künstlicher Agentenrun für invalides Ticket oder Base-Adoption.

V0.5: Ticketansicht zeigt kanonischen Issue-Guard inkl. ursprünglich betroffener Membership, vorgeschlagenen Owner-Wechsel und Abgleichstatus. Claim max/versucht, Deadline und verbrauchte Episode anzeigen. Recovery-Anweisung unterscheidet unbewiesene initiale Publikation (autorisierte Rückkehr zu Agent Review) von späterem menschlichem Konflikt (Human Review); kein eigener Status-Schreibbutton zur Abnahme.
