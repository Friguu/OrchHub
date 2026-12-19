# Review-Entscheidungen v0.2
Quelle: unabhängiger Codex Architekturreview vom 19.12.2026 (21 Findings). Diese Matrix bewertet **Spezifikationsmaßnahmen**, nicht implementierte oder produktiv nachgewiesene Fixes. Vertragsänderungen sind zur erneuten unabhängigen Prüfung vorgelegt.

## Userentscheidungen
1. C01: frühere Worker-Account-Empfehlung ausdrücklich zurückgenommen; vorhandene CLI-Konfiguration unverändert, keine zusätzliche OS-Isolation durch Orchestrator. Bewusst akzeptiertes Risiko inkl. Verification/Repo- und Gate-Datenzugriff unter gleicher Identität. Keine automatische Permission-Absenkung; keine Behauptung technischer Sandbox.
2. Verwaltetes Repository, separater User-Checkout.
3. No-op nach Review mit leerem Nachweis-Commit.
4. Ein führendes Board, Konflikte blockieren, keine Spiegelung.
5. Dauerhafter Push-/Sync-Fehler pausiert Projekt bis behoben.
6. Jira Cloud.
7. Verknüpftes Bug-Ticket, Original in Human Review, kein zusätzliches Ablehnungsfeld.

| ID | Einstufung v0.2 | Konkrete Maßnahme | Beleg / Abnahme |
|---|---|---|---|
| C01 | ACCEPTED RISK – nicht behoben | OS-Isolation aus Scope; vorhandene CLI Auth/Permissions nicht absenken; Worktrees nur Arbeitsstandisolation | 01/02/03/12/14, T38 |
| H01 | Vertrag überarbeitet | Alle Kandidaten einziger Parent Base, auch Fix und No-op; keine nachträgliche Squash-Promotion | 03/12, T27, F2 ausstehend |
| H02 | Vertrag überarbeitet, Nachweis offen | verwalteter nicht ausgecheckter Zielref per CAS, separater Checkout, eindeutige Konfliktauflösung | 03/13, T27, F2 |
| H03 | Vertrag überarbeitet, Anbietergrenzen bleiben | explizite Schreibverantwortung, fresh read/write/readback, beobachtete späte Konflikte, unbeobachtete nicht garantierbar | 02/03/13, T28, F4/F5 |
| H04 | Vertrag überarbeitet | durable intent, prepared/dispatching/confirmed/failed_known/unknown; aktionsspezifische Nachweise | 05/13, T28/T29 |
| H05 | Vertrag überarbeitet | Übergänge, Ressourcenbesitz, Cancel/Recovery, persistente Budgets, Publish-Pause | 03/13/05, T29/T36 |
| H06 | Vertrag überarbeitet + Schemata vorhanden | 3 versionierte Result-Schemas, Prioritätsmatrix, technischer Fehler schlägt fachliches Finding | 12/schemas, T30; Schema-Validierung 15 |
| H07 | Vertrag überarbeitet | leerer Nachweis-Commit, expliziter dependency revoke, Bug-Link + Human-Actor-Evidenz, mehrfach Bugs | 03/13, T31, F7 |
| H08 | Vertrag überarbeitet | issue/membership/owner separat, unique Repo-Identity, keine Cross-Vendor-Spiegelung | 05, T32 |
| H09 | Vertrag überarbeitet | observation/episode/revision getrennt, outbox an observation | 05/13, T32 |
| H10 | Machbarkeit offen | begrenzter Publisher-Vertrag, erneute Validierung, sichere Open→Ready Anlage, keine Context Reads; keine Behauptung funktionierender Writes | 07/14, T33, F6 |
| H11 | Vertrag überarbeitet, Runtime-Nachweis offen | SQLite >=3.51.3, FULL/WAL, durables Artifact, Backup-Generation + Restore-Reconcile | 05, T34, F1 |
| M01 | Vertrag überarbeitet | Resolver und Providerprovenance, caps, finite numerics, lexical integers | 04/schema, T35 |
| M02 | Vertrag überarbeitet, Roundtrip offen | ADF top-level Marker, payload cap, Roundtrip-Test | 04/07, T33, F5 |
| M03 | Vertrag überarbeitet | Ready episodes, Retry/Limit-Budgets, Slot und Resume-Bindung | 05/13, T32/T36 |
| M04 | Vertrag überarbeitet | API global/projekt pause/resume, current blocker mit Stage/Evidence | 02/05/06/13, T36 |
| M05 | Vertrag überarbeitet | Nachweis-Refs, geprüfte Toolchain, Test-SHA nach Bugfix | 03/05/06, T31 |
| M06 | Vertrag überarbeitet | local bootstrap/auth für alle Reads/SSE, raw vs redact, exponierte Outputs | 02/05/06, T37 |
| M07 | Vertrag überarbeitet | Phase 0.5, Layer-Exit-Kriterien ohne spätere Komponenten | 09/14, Review |
| L01 | Korrigiert | 0-Test als historischer Beleg, null getrennt erneut geprüft | 10/15, T35 |
| L02 | Vertrag überarbeitet | Free-space/Log/Backpressure, Evidence retention | 05/06/08, T34 |

## Technische Entwurfsentscheidungen (nicht separat vom User festgelegt)
- Numerische Caps, Retry-/Limit-/Push-Budgets, Session-Timeout, ADF-Marker und Browser-Bootstrap; bewusst als konkrete Implementierungsdefaults festgelegt, überprüfbar im Review.
- Human Actor-Evidenz durch verfügbares Board-Audit; falls nicht vorhanden, explizite autorisierte Board-Kommentarfreigabe als technischer Fallback. Kein neues Ablehnungsfeld; konkreten Weg in F7 beweisen.
- SQLite Mindestversion 3.51.3 statt mehrerer Backport-Zweige; offizielle Quelle https://sqlite.org/wal.html#the_wal_reset_bug.
- Eng begrenzte Cloud-Publisher-Alternative nur nach Nutzerfreigabe, falls native Workspace-Tools nicht genügen. Kein öffentlich erreichbarer lokaler Dienst.
- F1/F2 vor Foundation; übrige Spikes vor abhängigen Modulen, nicht alle vor reiner Phase-1-Domainarbeit. Technischer Plan zur Review-Freigabe, kein Produkt-Go.

Die harten externen Fähigkeiten sind ausdrücklich nicht verifiziert. Spezifikations- und Schema-Review wiederholen; C01 nicht erneut als Pflicht zur zusätzlichen Sandbox verlangen, sondern prüfen, ob Restrisiko korrekt ausgewiesen ist und normale CLI-Schutzregeln unverändert bleiben.

## Zweites Review
Diese Matrix dokumentiert den historischen v0.2-Stand der ersten Review-Runde. N01–N12 und verbleibende Nachweise siehe 16_FOLLOWUP_REVIEW_DISPOSITION.md; bei abweichenden Detailverträgen gelten die normativen v0.3-Dokumente.
