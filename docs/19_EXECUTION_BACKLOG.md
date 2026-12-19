# Orchestrator V2 – Schritt-für-Schritt-Implementierungsplan v0.5

Stand: 19.12.2026. **Ausführbarer Arbeitsplan für Codex/Claude und menschliche Reviews**, kein bereits ausgeführtes Implementierungsprojekt. Alle Arbeitspakete sind offen. Normative Basis: Anforderungen 01, Workflow 03, Issue-Vertrag 04, Datenmodell 05, Ergebnisvertrag 12, Zustandsvertrag 13, Spikes 14, Pflichtmatrix 08. Das Paket wird in ein neues, separates Git-Repository übernommen, nicht in V1 oder ein Spielprojekt. Arbeitsname Orchestrator V2; Repository-Name/Pfad vom User. Keine automatische Agenten-Queue für die initiale Entwicklung nötig.

## Ablauf pro Arbeitspaket (verbindlich)
1. User gibt genau ein nächstes Arbeitspaket frei. Vorherigen Commit, offene Blocker, Abhängigkeiten und Spezifikationsrevision prüfen. Keine unbestätigten Voraussetzungen als bestanden markieren.
2. Implementierungsagent liest die relevanten normativen Dokumente und aktuellen Quellcode, nennt konkreten Scope, ändert nur dieses Paket. Keine autonome Architekturänderung, keine produktiven Board-/Repo-Writes; keine Installation/Live-Aufrufe ohne separate Freigabe. Hypothesen über externe Fähigkeiten nicht als implementierten Vertrag ausgeben.
3. Entwickler führt benannte Unit-/Integrations-/E2E-Tests und relevante bisherige Regressionen aus, liefert Dateien, Befehle, Exitcodes, PASS/FAIL/SKIP mit Gründen, neue technische Erkenntnisse, Restlücken und ggf. Commitvorschlag. Bei fehlgeschlagenem Spike liefert er Belege/Alternativen, stoppt die abhängige Arbeit.
4. Separater Review-Auftrag gegen die tatsächliche Änderung, unabhängiger Reviewer (nicht der implementierende Agent), prüft Requirements, Findings, Regressionen, Testlücken und Scope. Fix/Re-Review nur für bestätigte Probleme. Relevante CRITICAL/HIGH oder fehlender Pflichtnachweis = kein nächster abhängiger Schritt. C01 bleibt akzeptiert, nicht als Bug wieder aufrollen.
5. User akzeptiert Paket und Commit (oder autorisiert Commit separat), protokolliert HEAD und Evidenz in `IMPLEMENTATION_STATUS.md`. Start des nächsten Pakets erst danach. Keine automatische Freigabe bloß aufgrund eines Agenten-PASS. Abhängige Pakete bei FAIL/UNKNOWN nicht starten; unabhängige isolierte Untersuchungen dürfen ausdrücklich freigegeben werden.
6. Bei Phasenwechsel zusätzlich Phasen-Gate unten prüfen. Die 62 Pflichtfälle sind über Schichten verteilt; erst später ausführbare Teile klar als ausstehend bezeichnen, keine globalen PASS-Behauptungen.

Statuswerte je Paket: NOT_STARTED, IN_PROGRESS, BLOCKED, REVIEW, ACCEPTED. Format des Fortschrittsprotokolls: Paket-ID | Status | Baseline-HEAD | Ergebnis-HEAD (falls committed) | Evidenzpfad | offene Findings | Freigabe/Datum | nächster freigegebener Schritt. Tests und Spike-Berichte versioniert, keine Credentials/produktiven Chatlogs committen. Kein globaler Volltest vor Existenz der jeweiligen Schicht erzwingen; am Phasenende gesamte bis dahin vorhandene Suite.

## 0. Start und Feasibility (zuerst auf dem Windows-Zielrechner)
Die Tests des alten Orchestrators und die Spezifikationsproben sind keine Feasibility-Belege. F1/F2 müssen vor Phase 1 bestanden sein. F2b vor Phase 3, F3 vor Phase 2, F4/F5/F7 vor Phase 4, F6 vor betroffenem Integrationsdesign (spätestens Phase 6). Alle Spikes in temporären Repos, DBs und Test-Boards, reale Anbieter nur nach separat bestätigter Freigabe. Phase 0.5 ist schrittweise: zunächst F1 und F2, übrige Spikes in dieser Tabelle an ihren Gates. Nummern F2b etc. entsprechen Fachvertrag 14, nicht notwendigerweise numerischer Ausführungsreihenfolge.

| ID | Voraussetzung | Auftrag / Liefergegenstand | Abnahme / Stop |
|---|---|---|---|
| P00 | Userfreigabe | Neues Repo an gewünschtem Pfad einrichten, v0.5-Dokumente/Schemata/Testskripte unverändert übernehmen, Baseline commit nach Freigabe, Statusprotokoll, getrennte temporäre Spike-Verzeichnisse. | Alle bisherigen Proben; keine Datei in V1/Produktivrepo verändert; clean diff/HEAD dokumentiert. |
| F1a | P00 | Read-only Inventar auf Windows: Python/Interpreterpfad, tatsächlich gelinktes sqlite3, Git, node/npm, Codex/Claude-Verfügbarkeit und Versionen (keine Auth/Config ändern), Toolchain- und OS-Versionen. SQLite >=3.51.3 verifizieren; falls nicht erfüllt kompatible Runtime-Optionen mit Quellen/Installationsfolgen dokumentieren, User entscheidet. | Ausgaben und konkrete Runtime-Pfade, kein stilles Update. Bei SQLite zu alt BLOCKED; nach autorisierter Installation denselben Probe-Befehl erneut ausführen. |
| F1b | F1a PASS | Isolierter SQLite-Prototyp: WAL/FULL/foreign_keys, konkurrierende Connections, durable Intent + CAS, Kill/Restart, Lock/Busy; DB Online Backup, Artefaktmanifest und Git-Bundle (lokaler Commit ohne Push), Restore in neues Repo, newer Fake-Git-/Board-Effekte. | F1, T19/T24/T34/T48: Daten/Ref/SHA wiederherstellbar; fehlende/neue Evidenz Quarantäne, keine Mutation im Original; Bericht PASS/FAIL/UNKNOWN. |
| F2 | P00 | Lokaler Git-Spike mit C1 FAIL, C2 PASS, leerem Nachweis-Commit, single-parent, CAS vor/nach Crash, separatem Nutzercheckout, Fetch-only/Adopt-Base. | F2/T27/T39: exakter SHA, kein C1 im Zielbranch, kein unautorisierter FF/Overwrite, Reconciliation; kein Push. |
| F3 | P00 | Windows-Prozessfixtures und Provider-Capability-Spike: gepinnte Codex-/Claude-Versionen, CLI-Auth/Permissions unverändert, JSON/result-Format, terminal/Exit, Sessionbindung, Job Object/Kindprozesse (auch Setup/Check), Timeout/Cancel/UTF-8. Reale Modell-Smokes separat freigeben. | F3/T23/T41: eindeutiger Ende-Nachweis; bei unklaren Prozessen Guard halten; dokumentierte Capability beider Provider; kein ungeprüftes Rechte-Override. |
| F2b | F2 PASS | Temporäres Bare-Remote: atomarer existing-ref expected SHA + Ancestry, Lösch-/Update-Race vor Verbindungsaufbau/bis serverseitiges Update, Response loss, equal/descendant/divergent/deleted. | F2b/T45/T54 vollständig; vorherige Review-Teilprobe zählt nur als Teilbeleg; kein Force-Overwrite/Neuanlegen; Zielnachweis != Aktionsnachweis. |
| F4 | P00, gesonderte Sandbox-Freigabe | GitHub Projects: Board/Repo-/Membership-IDs, Pagination, Auth, Statusoptions/field mutation, Issue-Kommentare, Race-/Scope-Nachweise, Sandbox Readback, Branch-Regeln. | F4/T16/T21/T59; keine erfundene Remote-CAS; tatsächlicher Zielremote-Smoke zusätzlich vor Auto-Push-Aktivierung. |
| F5 | P00, gesonderte Sandbox-Freigabe | Jira Cloud: Board/Projekt/Issue-ID und Transitionen, Required Fields, ADF-Roundtrip, Body-Limits, Automation, Actor, Issue-Scope über Boards. | F5/T16/T21/T33/T59; verlustfrei, richtige Identität, keine ungeklärte Statusfreigabe. |
| F7 | F4/F5 Erkenntnisse, Sandbox-Freigabe | Menschliche Done-Evidenz, Marker vor Human Review, Actor/Audit/Kommentar-Fallback, Bug-Episoden, früher Done-Klick/Crash, autorisierte Korrektur Agent Review und erneuter bestehender Sync. | F7/T31/T43/T55/T61; keine automatische Abnahme, Beleg von technischer vs menschlicher Finalisierung. |
| F6 | P00, konkrete ChatGPT-Workspace-Freigabe; früh vor Connector-/Publisherdesign | Test tatsächlicher autorisierter Schreibtools für beide Boards; gemeinsamer Validator/Release-Marker, Open/Ready, gestufter Batch mit tatsächlichen Keys, Unknown/Resume, keine Kontextreads. Repo/Doku/Brain nicht lesen. | F6/T22/T33/T50/T57/T62. Native Tools bevorzugen; wenn nicht ausreichend, explizite Entscheidung über begrenzten Publisher. Kein öffentlicher localhost und kein automatisches Infrastrukturprojekt. |

**Reihenfolge am Anfang:** P00 → F1a → F1b → F2 → Gate G0. Falls F1a blockiert, darf F2 nach ausdrücklicher Freigabe bereits isoliert laufen; dadurch wird G0 nicht bestanden. F3/F2b anschließend jeweils vor abhängiger Phase, F6 frühzeitig vor betroffenen Integrationsentscheidungen, F4/F5/F7 vor Board-Implementierung. Keine Feasibility-Writes in reale Projekte.

## 1. Foundation – noch keine echten Board- oder Provider-Adapter
Vorschlagsstack aus 02: Python/FastAPI, SQLite, React/TypeScript. Pinning und Packaging an F1a orientieren. Empfohlene Struktur: backend/orchestrator/{domain,validation,persistence,config,scheduler,workflow,providers,git,verification,connectors,api,sessions}, frontend/, tests/{unit,integration,e2e,fixtures}, spikes/, docs/, schemas/. Modulstruktur darf begründet angepasst werden, solange ein Backend die Workflow-Entscheidungen trifft und kein LLM integriert wird.

| ID | Voraussetzung | Auftrag / Liefergegenstand | Mindestabnahme |
|---|---|---|---|
| A01 | G0 | Neues Anwendungsskelett, lokaler Build/Tests, type/lint tooling, Runtime-Boot-Check, Projektkonventionen, kein globaler Installer, Version-/Dependency-Lock. | sauberer Offline-Testlauf, tatsächlich gelinktes SQLite >= Mindeststand, keine echten CLI/Board-Calls. |
| A02 | A01 | Domain-Typen und zentrale State-/Owner-/Action-/Event-Verträge, positive aktive Zustandsliste, unabhängige Abnahmeprojektion, Fehlerklassen. | T39–42/T51–53/T59/T60 Domain-Teil; illegaler/stale Übergang kein Erfolg, keine Mutation terminaler Runs. |
| A03 | A02 | Strict JSON-/Fence-Parser, Schema-Registry, exact decimal/Integer/Duplicate-Regeln, Rollenresolver/Provenance, gemeinsames Validator-Release-Modell und Konformitätsvektoren, Konfigurationsrevisionen. | T01/T02/T35/T44/T47/T49/T57 Schema-/Parser-Teil; fester Schema-Payload, keine stillen Overrides. |
| A04 | A02/A03 | SQLite-Migrationen, DB-Adapter, Events/Observations, Repo-Leases, Issue-/Membership-/Owner-Identität, issueweite Guards, Bug-Graph, aktive Indizes, durable Action-/Outbox-Speicherung, Artefaktmetadaten. | T19/T24/T42/T51/T53/T59 DB-Teil inkl. konkurrierenden Verbindungen, unknown über Membership-Wechsel, terminale Unveränderlichkeit. |
| A05 | A04 | Transaktionaler Command-/Dispatch-Reducer, CAS Owner/Version/Lease, Pause/Cancel/Deadline, Claim-Budgets/Terminalisierung, Timer/Retry/Fallback-Modelle, Prozess-/Slot-Reservierung ohne echte Prozesse. | T29/T36/T40/T46/T51/T52/T59/T60 inkl. Crash-Fixtures, Claim-Ende freigibt Repo ohne Auto-Reclaim; alter Unknown blockiert Issue. |
| A06 | A05 | Normalisierte Board-/Provider-/Git-Fake-Verträge, Ready-Episoden, Priorität/FIFO, Dependency-Freigabe/Widerruf, Scheduler, read-only Doctor (Errors-only). | T03–05/T18/T26/T32; exakt eine Issue-/Repo-Ausführung, unabhängige nach Blocker, Preflight ohne Writes. |

## 2. Provider und Transparenz
| ID | Voraussetzung | Auftrag / Liefergegenstand | Mindestabnahme |
|---|---|---|---|
| B01 | G1, F3 PASS | Gemeinsamer Windows-Prozessmanager: Prozessbaum/Job Object, Start/Stop/Timeout, identity und Recovery, P für alle Prozesse, S nur Provider. Fake-CLI Fixtures. | T23/T41: Parent beendet, Child lebt -> Lease halten, unbekannter Ausgang kein Retry, keine CLI-Rechteänderung. |
| B02 | B01 | Codex-CLI-Adapter (Capabilities, strukturierte Antwort, Exit/Event, Session, configurable model/provider, limit errors), deterministischer Promptbundle-Aufbau. | T06/T10/T11/T30/T38/T47/T49 mit Fakes, realer Smoke nur autorisiert. |
| B03 | B01, B02 gemeinsamer Vertrag | Claude-CLI-Adapter mit demselben Ergebnis-/Invocation-Vertrag, keine Session-Übertragung zwischen Providern; Adapter-Conformance. | dieselben relevanten T06/T10/T11/T30/T38/T47/T49; tatsächliche Capability gepflegt. |
| B04 | B02/B03 | Lokales append-only Invocation-/Event-/Artifact-Recording, tatsächlich übergebene Prompts und exponierte Antwort/Tool-Events, Redaction/Replay, Retry-/Credit-/Rate-/Fallback-Klassifikation und finite Budgets. | T10/T11/T20/T34/T36/T37/T46, keine erfundenen Kosten/Outputs, roh vs redigiert, keine eigenen KI-Aufrufe. |

## 3. Workflow, Review-Loops und Git
| ID | Voraussetzung | Auftrag / Liefergegenstand | Mindestabnahme |
|---|---|---|---|
| W01 | G2, F2/F2b PASS | Managed-Repo/Worktree-Manager, canonical repo/OS-DB lock, Read-only Fetch/Adopt-Base, Candidate-Commit (direktes Kind, auch No-op), artefaktgebundener SHA. | T12/T13/T27/T39; kein direktes Zielbranch-Write durch regulären Agenten, C1 unerreichbar. |
| W02 | W01/B04 | Verification-Profilmanager (Setup/Check, Pflichtcheck-Menge, P-Guard), SHA-gebundene Evidence. Deterministische Review-/Fix-/Result-Präzedenz und Round-Budget, Project Brain änderbar nur im geprüften Kandidaten. | T07–09/T30/T41/T47/T56; technische Fehler nie Fachrunde, kein leeres Pflichtcheck-PASS. |
| W03 | W01/W02 | Git-Promotion per CAS, Push-Adapter mit capability guard, Publish-Intent und Reconciliation, Wiederaufnahme ohne erneuten Agenten, SHA/Tree/Parent und Nachweisrefs. | T12/T14/T15/T27/T45/T54, ext. CAS, Unknown, keine automatische Ref-Erstellung. |
| W04 | W03/A06/B04 | Durchgängiger Workflow mit Fake-Boards/Providern und echten temporären Git-Repos: Implement→Check/Review→Fix→PASS→Promotion→HR-Sync; Failure-/Cancel-/Restart-Recovery. | T05–18/T25/T29/T40/T46/T55/T60, deterministische E2E, kein Agenten-Publish; HR initial fake proof. |

## 4. Boards und menschliche Abnahme
| ID | Voraussetzung | Auftrag / Liefergegenstand | Mindestabnahme |
|---|---|---|---|
| D01 | G3, F4/F5/F7 PASS, F6 Designentscheidung vor betroffenem Teil | Gemeinsamer Board-Connector-Vertrag, Discovery/Pagination/Statusmapping, Poll/Remote-Observations, Issue-Guard/Owner-Scope, outbox/reconcile, Auth-Referenzen. | T03/T14/T16/T21/T32/T59; partial read kein Ready, keine erfundene Remote-Atomizität. |
| D02 | D01/F4 | GitHub Projects-Adapter: Projects/Repo/Statusfelder, issue/item identity, Status-/Kommentar-Write, Verify/Retry. | Adaptertests + kontrollierter Sandbox-Smoke T16/T21/T28/T33/T59; Auth, Pagination, Fehler. |
| D03 | D01/F5 | Jira-Cloud-Adapter: Project/Board/Transitions, ADF, issueweite Mutation, required fields, status & actor evidence. | Adaptertests + kontrollierter Sandbox-Smoke T16/T21/T28/T33/T59; Roundtrip und Board-Wechsel. |
| D04 | D02/D03/F7 | Human-Review-Publikation, Release-Record/Marker, frühes Done/Agent-Review-Korrektur-Recovery, Acceptance-Graph/Bug-Tickets, neue Teststände, menschliches Done und Widerruf, unabhängige Folgetickets. | T17/T31/T43/T55/T61 mit Fake und kontrollierten F7-Boards; keine UI-/Agenten-Abnahme, kein Re-Implement bei Sync-Recovery. |
| D05 | D04/W04 | Full integration E2E auf je Sandbox-Board oder realistisch kontrollierten Testkonnektoren, separate Live-Reports für Rechte, Mutation, Observations und Recovery. | T25 auf beiden Boards; echte Sandbox/Actor-Nachweise wo erforderlich, nur nach Freigabe; keine produktiven Board-Writes. |

## 5. UI – lokale Browser-Anwendung
| ID | Voraussetzung | Auftrag / Liefergegenstand | Mindestabnahme |
|---|---|---|---|
| E01 | G4 | FastAPI Loopback/Session-CSRF/Origin, Read-/Command-API, SSE-Replay, schema/validate/health/errors-only, Windows manueller Start/Stop. | T20/T26/T37, sichere Commands mit expected version, keine duplicate workflow logic. |
| E02 | E01 | React/TS UI-Grundgerüst, Dashboard, Projekt-Wizard mit GitHub/Jira Discovery und Statusmapping, Repo/Branch/Provider/Check/Priorität/Push-Fähigkeit, Validate/Activate. | T21/T26, invalid config blockiert Aktivierung, UI-Accessibility/Browserprüfung. |
| E03 | E02 | Ticket-/Run-Details, aktuelle Blocker/Recovery/Pause/Cancel, SHA/Teststand/Acceptance/Bug-Links, Read-only Agenten-Chat mit Prompt/Response/Event-Tabs, Filter/Logexport ohne Eingabefeld. | T20/T37/T55/T59/T60/T61 Darstellung, SSE-Reconnect/UTF-8, User kann nicht über UI Done setzen. |
| E04 | E03 | UI E2E: beide Wizard-Wege mit Mocks, Status-/Timeline-Darstellung, Konflikte/Recovery, responsive Desktop-Ansicht und visuelle Review, keine erfundenen Labels. | T20/T21/T26/T37; Browser-Tests und überprüfte Screenshots. |

## 6. ChatGPT-Skill
| ID | Voraussetzung | Auftrag / Liefergegenstand | Mindestabnahme |
|---|---|---|---|
| S01 | G5, F6 mit bestätigter Architektur | Gemeinsamer freigegebener Validator-Release inkl. tatsächlicher Publisher-Artefakte, kleinstmöglicher autorisierter Schreibvertrag, durable Publisher-Operationen/Receipts, Release-/Payload-Drift, Unknown-Recovery. | T22/T33/T44/T57/T62; keine Kontextreads, keine unklare zweite Anlage. Bei nicht verfügbarer nativer Fähigkeit nur User-freigegebenes Design. |
| S02 | S01 | ChatGPT Skill nach Skill-Erstellungsworkflow: Feature-Gespräch nur mit Userkontext, feste JSON-Vorschau, explizit Open/Ready, gestuft abhängige Tickets. | Tool-Spy, echte Keys statt Platzhalter, individuelle Zustimmung, kein Repo/Doku/Brain/bestehende Issues, kein Skill für lokale CLI. |
| S03 | S02 | Beide Sandbox-Publish-Wege (GitHub Projects/Jira) vollständig validieren; Trace je Issue, Unknown-/Batch-Szenarien prüfen. | F6/T50/T57/T62 real nachgewiesen; beide Systeme oder kein vollständiges Produkt-GO. |

## 7 und 8. Stabilisierung und Pilot
| ID | Voraussetzung | Auftrag / Liefergegenstand | Mindestabnahme |
|---|---|---|---|
| H01 | G6 | Windows Packaging/Launcher, lokale Daten-/Secret-Referenzen, produktiver Runtime-Check, manuelle Start/Stop/Recovery, Backup/Restore inklusive Git-Bundles und Artifactmanifest. | T19/T23/T24/T34/T37/T48/T58, Kill/Restart/Restore auf Windows, keine Daten-/Object-Verluste bei definierten Schadensfällen. |
| H02 | H01 | Vollständige Windows-Testmatrix T01–T62 mit Fault-Injection, alle Module, relevante Regressionen, reale CLI-/Sandbox-Belege getrennt, finale Architekturreviews. | Keine offenen relevanten CRITICAL/HIGH (C01 akzeptiert), keine relevanten ungeklärten Skips, vollständiger Produkt-Gate-Nachweis mit beiden Skill-Wege. |
| H03 | H02 | Benutzer-/Betriebsdoku, Installation/Upgrade/Backup/Recovery, Ticketvorlage/Skill-Nutzung, Pilot-/Rollback-Plan, keine automatische V1-Migration. | Dokumentierter Doctor, Restore und Setup anhand frischem Testprojekt verifiziert. |
| R01 | G7, ausdrückliche Pilotfreigabe | Pilot mit neuem Testprojekt (kein produktiver Altbestand), kontrollierte Feature- und Bug-Tickets auf einem Board, manuelle Abnahme, Logs und Review. | Erfolgreiche Pilotkriterien, User entscheidet produktive Aktivierung/weitere Projekte; V1 bleibt unverändert. |
| R02 | R01 akzeptiert, Userfreigabe | Schrittweise Rollout-Freigabe je Projekt, kontrollierte Status-/Repo-/Check-Zuordnungen und Backup, keine stillschweigende Migration. | Aktivierung nur nach Doctor + expliziter Freigabe, Push-Capability am jeweiligen Remote, keine Alt-State-Übernahme. |

## Phasen-Gates (kein automatischer Start)
| Gate | Erforderlich | Entscheidung |
|---|---|---|
| G0, vor Phase 1 | P00, F1a/F1b und F2 PASS; v0.5 Foundation-Verträge reviewt/freigegeben | Foundation starten oder Blocker beheben |
| G1, vor Phase 2 | A01–A06 ACCEPTED; F3 PASS | Provider starten |
| G2, vor Phase 3 | B01–B04 ACCEPTED; F2/F2b PASS | Workflow/Git starten |
| G3, vor Phase 4 | W01–W04 ACCEPTED; F4/F5/F7 PASS; F6-Designentscheidung vor betroffenen Integrationen | Board-Adapter starten |
| G4, vor Phase 5 | D01–D05 ACCEPTED | UI starten |
| G5, vor Phase 6 | E01–E04 ACCEPTED; F6-Architektur/Capability vorhanden | Skill starten |
| G6, vor Phase 7 | S01–S03 ACCEPTED; beide Direct-Publish-Belege | Stabilisierung starten |
| G7, vor Phase 8 | H01–H03 ACCEPTED; alle T01–T62 in anwendbaren Schichten, echte Windows- und Sandbox-/Provider-Nachweise bestanden, Userfreigabe | Pilot starten, noch kein breites Produkt-Go |
| G8, Rollout | R01 Pilot akzeptiert und R02 je Projekt freigegeben | Projektbetrieb aufnehmen |

Ein Paket darf trotz späterem fehlendem Live-Nachweis nur als expliziter beschränkter Meilenstein weiterverwendet werden, nie als vollständige Freigabe eines abhängigen Moduls. Keine fachlichen Gates umgehen. F6 kann frühe rein lokale Arbeiten nicht blockieren. Stop bei gescheitertem oder unbekanntem erforderlichem Nachweis, dann gezielte Entscheidung statt blind neuer Architekturversion.

## Wiederverwendbarer Codex-Auftrag (pro Paket)
> Arbeite ausschließlich Paket [ID] aus docs/19_EXECUTION_BACKLOG.md auf Basis der freigegebenen Spezifikation v0.5 und des dokumentierten Baseline-HEAD ab. Lies die betroffenen normativen Verträge und prüfe alle Voraussetzungen. Wenn eine Voraussetzung fehlt, stoppe mit Diagnose statt mit späteren Paketen zu beginnen. Implementiere nur diesen Scope (bei einem Spike ausschließlich isolierten Prototyp mit dokumentiertem Nachweis). Keine Änderungen an V1, Produktivprojekten oder Boards, keine Modellnutzung, Installation, Rechteänderung oder Remote-Writes ohne eigene ausdrückliche Freigabe. C01 bleibt akzeptiert; keine zusätzliche OS-Isolation. Führe benannte Pflicht- und relevante Regressionstests aus. Liefere Dateien/Änderungen, genaue Testbefehle/Ergebnisse/Skips, Scope-Abweichungen, alle offenen Risiken und eindeutiges READY FOR REVIEW oder BLOCKED. Keine automatische Freigabe oder Fortsetzung in nächstes Paket.

## Wiederverwendbarer Review-Auftrag
> Reviewe ausschließlich Paket [ID], den Diff gegen dokumentierten Baseline-HEAD, die relevanten Verträge und seine Soll-Abnahme. Prüfe tatsächliche Tests, Race-/Recovery-/Failure-Fälle der Schicht und Regressionen. Bei Spike: validiere konkrete Umgebung und Evidenz, keine überzogenen Schlussfolgerungen aus Teilproben. Reproduziere relevante Fehler isoliert, verändere keine Produktivdaten. Liste CRITICAL/HIGH/MEDIUM/LOW mit Datei/Zeile, Reproduktion, Auswirkung, Fix und fehlendem Nachweis. Urteil: GO für Paketabnahme / GO mit dokumentierter Einschränkung (keine Pflichtgates verletzen) / NO-GO. Keine Implementierung, keine nachfolgende Phase starten.

**Nächster freizugebender Auftrag:** P00 – separates Repository/Baseline, dann F1a (Runtime-Inventar am Windows-PC). Falls das neue Repo und die Baseline bereits vorhanden sind, zuerst P00 lesend verifizieren, nicht nochmals initialisieren. Keine Installation oder produktive Umsetzung in diesem Dokumentationsstand.
