# Bestandsaufnahme V1
Quelle: vom User bereitgestelltes codex-orchestrator(4).zip; Archiv mit 3.563 Einträgen, davon 2.783 unter projects und 707 unter .git. Der aktuelle Arbeitsbaum ist die Referenz, nicht ein behaupteter Git-Commit. Analyse anhand der extrahierten Quelltexte, Schemata, Tests und aggregierter Queue-Feldnutzung. Keine realen Coding-Agenten oder Board-Aufrufe; keine Projektzustände extrahiert oder verändert.

## Umfang und Architektur
- orchestrator.py: 5.674 Zeilen; Task-Lader/Defaults, Brain, Review-Worktrees, Store, Statusberechnung, Reports, Scheduler, Session-Resume, Limit-Parser, Verification, Doctor, Agent-Start, Git-Finalisierung, Recovery und CLI in einem Modul.
- agents/providers/codex.py: JSONL-Transport über CLI, Schema und optionale Session-ID.
- agents/providers/claude.py: stream-json -> gleiche Ereignissprache; raw provider-events zusätzlich. Plan-Modus für read-only, sonst bypassPermissions; **kein OS-Sandbox-Ersatz**.
- agents/implement.py, review.py: Rollenprompts, bindende Akzeptanz-/Qualitätsanforderungen, strukturierte Tests und Findings.
- integrations/github/{client,generator,sync}.py: gh-Adapter, deterministische JSON-Block-Extraktion, Task-Compiler, Gate-basierter Rückkanal, Sync-Journal.
- start_github_queue.py: Snapshot, Reservierung, Doctor, Run/Sync.
- tasks.schema.json: 21 Top-Level-Task-Felder, Feature/Verification/Loop-Subschemas; orchestrator.config.schema.json: Defaults/Provider/Brain.
- Testquellen: 206 test_* Methoden, darunter Fake-Provider. Siehe separaten Testnachweis.
- 7 reguläre tasks.json im Projektverzeichnis, zusammen 119 Task-Objekte; 119 mit ID/Repository/Agent/Modell/Dependencies/Prompt/Auto-Commit, 67 mit Feature, 31 mit Verification und Review-Worktree, 20 mit Review-Loop, 1 mit Sweep. Diese Zahlen sind keine Aussage über erfolgreiche Runs.

## Transfer-Matrix
| Bereich / Fundstelle | V2-Entscheidung | Begründung |
|---|---|---|
| agents/providers/*.py, agents/common.py | Übernehmen als Ausgangspunkt | Provider-neutraler Stream; CLI-Aufrufe, Berechtigungen und Resume unter Windows neu verifizieren; keine blinde Übernahme. |
| agents/schemas/*.json | Überarbeiten | Semantik erhalten, vollständige lokale JSON-Schema-Prüfung beider Rollen, strikte Gate-Invarianten; Brain-Änderungen vor finaler Review. |
| agents/{implement,review}.py | Übernehmen/überarbeiten | Zielgerichtete Prompts, Qualitätsvertrag, Findings; fix als separate Rolle mit Implementierungsvertrag. |
| orchestrator.py:273–909 | Überarbeiten | Typen/Defaults/Semantik, jedoch nicht mehr Queue-Paare und Fingerprints als Runtime-Steuerung. |
| 952–1568 Brain | Überarbeiten | Deterministische Kontextauswahl, Evidenz/Schema und Historie erhalten; keine nachträglichen Brain-Commits nach Gate. |
| 1573–1736 Worktrees | Überarbeiten | Implementierung UND Fix isolieren, Reviews an immutable commit; keine schreibbaren gemeinsam genutzten Junctions. |
| 1842–2079 Store | Verwerfen als Runtime-Engine | Atomare JSONs/Token-Idee nützlich, SQLite mit Transaktionen und Eventlog statt Snapshot-Dateien. |
| 2097–2220 Gate-Auswertung | Überarbeiten | Strikte Gate-Identität und Schema-Validierung wichtig; V2 bindet jedes Ticket-PASS an Kandidaten-Commit, nicht Feature-Namen. |
| 2275–2753 Morning Brief | Überarbeiten | Dashboard, exportierbarer Bericht und Evidence statt separater CLI-Hauptbedienung. |
| 2754–2810 next_task | Neu | Stoppt bei jedem failed; V2 lässt unabhängige Tickets weiterlaufen. |
| 2834–3146 Session/Provider/Limit | Überarbeiten | Resume an Provider/Run/Rolle/Commit binden, Fallback optional, Limit und Credit getrennte Klassifikation. |
| 3194–3344 read_result | Überarbeiten | Strikte Ergebnisprüfung und vollständige Stream-Aufzeichnung. |
| 3471–3669 Promptbau | Überarbeiten | Ticket-Snapshot, vorherige Findings, diff, Kontext und deterministische Reihenfolge. |
| 3670–3801 Prozess/Verification | Überarbeiten | Windows Job Objects/Prozessbaum, explizite Setup- vs Check-Phase statt npm-spezifischer Erkennung. |
| 4014–4374 Doctor | Übernehmen/überarbeiten | Read-only Health/Preflight und errors-only, neue Board/State/Worktree-Checks. |
| 4381–4911 run/apply/finalize | Neu | Durable Jobs, Kandidaten-Commits, striktes Gate, CAS-Promotion, getrennte Push/Sync. |
| 4932–5239 clarify/adopt external fix | Überarbeiten | Manuelle Retry-/Recovery-Aktion mit expliziter Revision, kein nachträgliches Manipulieren des historischen Reviews. |
| 5240–5674 Queue/CLI | Verwerfen als Primärsteuerung | Scheduler + Dienst + Browser-UI; Beenden/Resume bleibt. |
| integrations/github/generator.py | Überarbeiten | Fail-closed JSON-Parsing; statt Task-Paar-Compiler einen normierten Issue-Snapshot. |
| integrations/github/client.py | Überarbeiten | Discovery/Pagination/Status-IDs, einzelne Issue-Versionen, Berechtigungen; Board- und Issue-ID getrennt. |
| integrations/github/sync.py/start_github_queue.py | Neu | Vorhandene Idempotenz-/Reservierungs-/Journaltests portieren; Done nie automatisiert. |
| tests/* | Übernehmen als Regressionstest-Inventar | Fake-Provider und Fixtures portieren, echte Windows-Tests ergänzen. |
| vscode_orchestrator.py, Queue-Startskript | Verwerfen als Bedienweg | Manueller Dienststart und Browser. |

## Konkrete Risiken der direkten Portierung
1. Implementierung: _structured_output_error (3194ff) validiert implement nur Pflichtfeld-Anwesenheit und status, nicht alle Feldtypen. apply_outcome (4624ff) prüft blocked ausdrücklich beim Fix; der normale Implementierungspfad setzt hingegen agent_done. Beides wurde in-memory reproduziert (siehe Testnachweis), ohne Git- oder Projektänderung. Ein strukturell defektes Ergebnis oder blocked darf V2 nicht in einen erfolgreichen Implementierungsschritt überführen.
2. Git: finalize (4786ff) kann schon nach Implementierung auf dem Arbeitsbranch committen; finalize_review_fix analog. Das widerspricht V2: erst nach vollständigem Gate Zielbranch verändern.
3. Brain: finalize ruft apply_project_brain nach Review auf; dieses kann separate Brain-Commits erzeugen. Das ist in V2 nicht erlaubt, weil auch Brain-Änderungen auf dem geprüften Kandidaten liegen müssen.
4. Verification: _failed_dependency_install erkennt npm ci per Regex. Andere Installationsfehler können anders behandelt werden. V2 nutzt explizit typisierte Vorbereitung und Prüfung, nicht String-Heuristik.
5. Isolation: bestehender Review-Worktree spiegelt unter Umständen uncommittete Dateien und teilt Verzeichnisse über Junction/Symlink. Worktrees teilen Git-Metadaten und sind keine Sicherheitsgrenze. V2 prüft immutable Kandidaten, verbietet gemeinsam schreibbare Pfade und respektiert bestehende CLI-Rechte; zusätzliche OS-Isolation bewusst nicht im Scope (C01).
6. Gate/Sync: V1 kennt optionales Schlussreview und meldet anschließend done; V2 hat Human Review als getrennte, rein menschliche Abnahme. Spätere Änderungen dürfen nicht rückwirkend ein Ticket als unverarbeitet erscheinen lassen, aber der aktuelle Branch darf nicht als vollständig geprüft dargestellt werden.
7. Limit: V1 erkennt Limit-Text und Retry-Zeit, aggregiert aber unterschiedliche Limitursachen. V2 bewahrt rohe Evidenz, unterscheidet rate/credit/unknown; unbekannte Credits nicht als echte Rechnung interpretieren.
8. Queue: V1-Abhängigkeiten müssen bei GitHub-Import Teil derselben Auswahl sein. V2 benötigt dauerhafte, projektbezogene Auflösung über Ticket-Identitäten.
9. V1-Tests simulieren Provider/Board. Auch ein grüner Lauf ersetzt keinen Windows-Live-Test und keine realen GitHub-/Jira-Berechtigungen.

Diese Liste ist eine Architektur-Risikoanalyse und kein vollständiges erneutes Sicherheits-Audit der V1-Produktionsversion.

V0.2: User entscheidet bewusst gegen zusätzliche OS-Isolation; Risiken aus V1-Security-Analyse bleiben akzeptiert. Git-Kandidat und verwalteter Zielref werden logisch/operativ getrennt, nicht als Sicherheitsgrenze behauptet.
