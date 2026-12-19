# Architektur
Technischer Entwurf zur Freigabe. Modularer Monolith: React/TypeScript + FastAPI/Python + SQLite auf Windows; Frontend-Build wird vom gleichen lokalen Dienst ausgeliefert. Kein separater Datenbankserver, kein Cloud-Zwang. Start via PowerShell-Skript/Launcher; optionales Konsolenfenster, Browser öffnen. Manuelles Stoppen mit drain/cancel je nach Userwahl.

## Module und Verantwortlichkeiten
| Modul | Vertrag |
|---|---|
| domain | Typen, Issue/Run/Gate, pure Übergangsfunktionen; keine I/O. |
| validation | Strict JSON parser, schema registry, semantic resolver, overrides, safe paths; error paths. |
| config | Globale/Projektprofile, immutable Revisionen, Herkunft effektiver Werte. |
| persistence | Transaktionen, migrations, event journal, leases, outbox, artifact metadata. |
| connectors/base | discover, get/list, status/transition, create linked issue, comment, reconcile; vendor-spezifische IDs und Fehler. |
| connectors/github | Board + Repository + Issue separat; vorhandenen gh-Transport prüfen, ID-basierte Operationen, Pagination, Fehlerklassifikation. |
| connectors/jira | Jira Cloud (Userentscheidung); Projekt/Board/Status und tatsächliche Transitionen/Description-Format; Data Center nicht still unterstützen. |
| scheduler | Polls, priority/FIFO, dependency DAG, global/provider slots und Repo-Reservierung. |
| workflow | Persistente state machine, commands, technical/fachliche Budgets, gate & promotion. |
| providers | Codex/Claude-CLI adapter, capability probe, JSON schema, normalisierte + rohe Ereignisse, timeout/Resume. |
| git | Repo-Identität/Locks, isolierte Kandidaten, read-only Review-Evidenz, CAS-Promotion, Push-Reconciliation. |
| verification | Freigegebene Setup/Check-Profile, sichere argv, cwd, Logs und Auswertung. |
| context | deterministische Prompt-Templates, Feature-Snapshot, Diff, Brain-Kontext; kein KI-Aufruf. |
| sessions | append-only invocation history, normalized/raw events, artifact retrieval/redaction. |
| health | read-only doctor, strukturierte Checks und errors-only view. |
| api | Steuerbefehle und read-only Queries, Auth/CSRF, Eventstream; keine zweite Workflow-Engine. |
| frontend | Darstellung, Wizard, read-only Chats, explizite Operator-Aktionen; keine Statusentscheidungen. |

Datenfluss: Board -> Connector -> normalisierte Revision -> Schema/Semantik -> persistierter Run-Snapshot -> Scheduler -> Workflow -> Git/Provider/Verification -> Gate -> Promotion -> Outbox -> Board. UI liest DB und Eventstream.

## Connector-Vertrag
- Stable identity: provider + instance + immutable issue ID; human-readable Key und URL sind Anzeige. Board item ID separate Mapping-Tabelle. Deduplizierung auch über mehrere Boards. Konfigurationsfehler bei konkurrierendem Besitz desselben Issues statt Doppelstart.
- Vollständige paginierte Discovery; Cursor und Status-IDs persistieren. Jira verfügbare Transitionen prüfen, GitHub Statusoptionen prüfen. Fehlende Option/Workflow-Transition blockiert Aktivierung bzw. Aufnahme.
- Markdown+JSON bei beiden Boards semantisch verlustfrei lesen/schreiben. Jira Rich-Text-Konvertierung muss Codeblock exakt rekonstruieren; kein Rich-Text-HTML ausführen.
- Polling mit Backoff, jitter nur für Transport (Scheduling bleibt nachvollziehbar); frische Remote-Lesung vor Claim, Promotion und Statusmutation. Teilweise Serverantworten nicht als Entfernen/Ready interpretieren.
- Remote-Änderungen mit expected observation/status/revision; nur Connector-CAS wenn belegt, sonst fresh read -> write -> readback. Kein Versprechen, unbeobachtete Read/Write-Rennen zu erkennen oder zu verhindern; App und Menschen haben definierte Schreibphasen, siehe 03/13. Erkanntes Race vor Promotion sperrt, nach Integration Konflikt ohne Revert. Kein globaler atomarer Zeitpunkt.
- Board-Ausfall: neue Claims und Promotion pausieren; bereits laufender Agent darf sicher im Worktree fertig werden. Outbox persistiert; keine Umklassifizierung nach Ready bei Lesefehler.
- Kommentare mit Run-/Ereignis-ID, Marker und Inhalts-Hash; bei unklarem Ausgang reconcile-only; fehlender Marker allein kein Beweis der Nichtausführung. Geschlossene/archivierte/gelöschte Tickets nicht ausführen.
- Auth über OS-Credential-Speicher oder bereits eingerichtetes CLI-Login; Berechtigung und Host explizit. Keine Tokens in SQLite-Klartext, argv, Issue, Export oder Prompt.

## API (Entwurf)
GET /api/v1/projects, /projects/{id}/health, /tickets, /tickets/{id}, /runs/{id}, /invocations/{id}/events, /schema/issue, /events (SSE zunächst); POST /projects (validate then save), /control/pause|resume, /projects/{id}/activate|pause|resume|sync|adopt-base, /runs/{id}/cancel|retry|recover, /tickets/{id}/dependencies/revoke|reinstate, /issue/validate, /issue/template. Kein /chat/send, keine API für Human Review->Done. Mutationen über Command Handler mit Audit und erwartetem State/version. Discovery testet read-only; echte Schreibberechtigung erst kontrolliert im Sandbox-Board testen. Konfigurationsänderung gilt für neue Runs; laufender Snapshot bleibt fixiert und kann durch Operator bewusst abgebrochen werden.
 
## Sicherheitsmodell
- Loopback-only Bind, Auth-Session mit lokal erzeugtem Geheimnis, Same-Origin/CSRF, Host-/Origin-Whitelist, keine permissive CORS; kein öffentliches Port-Forwarding. Frontend escaped alle Inhalte, CSP, keine untrusted HTML-Ausführung.
- Lokale Board-Bearbeiter mit Ready-Recht sind vertrauenswürdig; Issue-Inhalt bleibt untrusted Daten, darf System-/Sicherheitsvertrag nie steuern. Keine frei aus Tickets übernommene Shell, kein absoluter Pfad/CWD, keine Secrets/Override der Schutzregeln; Verification-Profil-IDs aus Allowlist.
- C01 akzeptiertes Risiko. Vorhandenes lokales Konto und CLI-Authentifizierung/Permissions nutzen, keine zusätzlichen OS-Sandboxes, ACLs, Worker-Accounts oder VM. Keine eigenmächtige Aktivierung von bypassPermissions oder Änderungen an bestehenden CLI/MCP-Konfigurationen. Bei CLI-Approval erforderlich: Blocked/Operator, keine automatische Umgehung. Kein absichtliches Weiterreichen von Board-Tokens im Agenten-Environment; unter gleicher Identität technisch dennoch erreichbar. Publisher ist logisch getrennt, keine manipulationssichere OS-Grenze. Agentenvertrag: kein Agenten-Push/-Commit/-Branch-Wechsel am verwalteten Ziel; Ref/Diff/Evidenz regulär prüfen. Git-Hooks/Filter/Buildskripte sind ausführbarer Code; User verantwortet Vertrauen in Repos/Profile.
- Path containment: canonical Git common-dir Identity, Windows case folding/junctions/symlinks, keine Traversal-/UNC-/ADS-Pfade aus Issue, kein Löschen fremder Worktrees. Worktrees außerhalb Nutzerarbeitsverzeichnis. Agent und Review getrennte Arbeitsstände, vorzugsweise eigene Git-Metadaten; nur Publisher integriert geprüften Commit im regulären Ablauf. C01 schließt Behauptung einer technischen Zugriffssperre aus.
- Logs: exakte CLI-Eingaben und exponierte Outputs lokal erfassen, redigierte Ansicht/Export standardmäßig. Kein Anspruch auf vollständige Secret-Erkennung. Warnung dass Logs sensible Daten enthalten können. Keine versteckten Gedankengänge, nur exponierte Nachrichten. Rohartefakte ACL-geschützt; keine automatischen Uploads.

## Externe Live-Verträge
Die genauen gegenwärtigen CLI-Flags, GitHub-/Jira-API-Scopes, Edition, Pagination, Board-Transitionen und ChatGPT-Tool-Fähigkeiten sind nicht live verifiziert. Pro Provider/Connector Capability-Spike und Contract-Test vor Aktivierung. Jira Cloud vs Data Center muss im Wizard explizit erkennbar sein; zunächst Cloud vorgesehen. Kein behaupteter ChatGPT-Zugriff auf localhost.

## Board ownership / Browser bootstrap
Ein kanonisches Issue, separate Memberships und ein explizit führendes Board (03/05). Konflikte bei mehreren konfigurierten Boards blockieren. Mensch schreibt Open/Ready/Done, Engine Implementation/Agent Review/Human Review/Blocked; Skill nur nach Userfreigabe Open/Ready. Kein automatisches Done durch Board-Automation zulässig. Keine CAS-Behauptung ohne Anbieterbeleg.
Loopback: lokaler Launcher erzeugt kurzlebigen einmaligen Bootstrap-Code (nicht persistiert, kein URL-Query-Log), Browser öffnet Loopback-Seite und tauscht Code einmalig gegen HttpOnly/SameSite=Strict Session-Cookie; Code nur über Fragment/POST, löschen aus History. Alle API Reads, SSE, Logs, Exporte und Mutationen authentifizieren; Host/Origin allowlist, CSRF-Token für Mutationen, CSP ohne fremdes HTML, Session inactivity timeout (Vorschlag 30 min) und expliziter Logout. Abgelaufene SSE Verbindungen schließen; erneuter Bootstrap nur lokal. C01 betrifft Agentenrechte unabhängig davon.

## Foundation-Präzisierungen v0.3
Backend hält getrennte Projektionen für Execution-Run und Human-Acceptance; terminale Runs unveränderlich. Status, Timer, Leases und Dispatch-Intents über atomaren CAS; Process-Guard auch für Setup/Check, nicht Provider-Slot. Operator-API adopt-base mit expected SHA/Version, pausiertem Projekt und vollständiger Reconciliation. Fetch-Adapter ausschließlich Tracking-Refs. Push-Aktion vs Remote-Zielbeleg getrennt. Backup selbstenthaltende Git-Bundles plus DB/Artefakte. Details 03/05/13.

## Foundation-Präzisierungen v0.4
Ein Dispatch-Handler mit aktionsspezifischen Owner-/Deadline-Guards (13), kanonischer Issue-Action-Guard (Membership-Daten als Zielscope/Evidence), Projektaktion mit exklusivem Repo-Lock statt künstlichem Run; Publisher separat. Release-Record vor Board-Transition, Abnahmegraph-Version, Validator-Release-Registry. GET /schema/issue liefert auch freigegebenen Validator-Manifest-Release; /issue/validate gibt tatsächlich benutzten Release und kontextabhängige Diagnosen zurück. Auto-Push-Capability und unabhängige Pflichtprüfung im Activation-/Claim-Guard.

## Foundation-Präzisierungen v0.5
Owner-Generation und Issue-Guard atomar bei Dispatch/Claim/Handover prüfen. Claim besitzt eigenes persistentes Budget ab Run-Anlage. API Recover unterstützt ausschließlich autorisierte Statuskorrektur und Resume des existierenden Sync; keine UI-Abnahme. Skill-Publisher gestufte Draft-Freigaben, keine nachträgliche Body-Mutation. Details 03/05/07/13.
