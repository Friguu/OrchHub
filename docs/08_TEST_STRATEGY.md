# Teststrategie
Live-Agenten und externe Boards niemals in Standardtests. V1 Fake-Provider portieren, deterministische Fake-Uhr und Fault-Injection verwenden; Tests in frisch erzeugten Repos/DBs/Mock-Boards, keine produktiven Projektfixtures oder Zugangsdaten.

## Pflicht-Testmatrix
| Test-ID | Szenario | Erwartung |
|---|---|---|
| T01 | strict JSON: Duplikate, 2 fences, NaN, Schema-Version, whitespaces, unbekannte Felder | kein Claim/Agent, konkrete Validierung |
| T02 | Schema valid aber unzulässiger Override/Path/Profile/Dependency-Zyklus | Blocked, keine stille Korrektur |
| T03 | Open→Ready, Start mit Ready; Poll mehrfach, zwei Worker/Boards, gleiche Feature-Namen | 1 Run pro stable ID, verschiedene Issues getrennt |
| T04 | Priorität/FIFO, höher priorisiertes blockiertes Ticket, mehrere Repos | nur ausführbare Tickets, Repo/Provider/Global cap |
| T05 | Dependency vor/nach gültigem commit, Human Review, Revert/Rewrite | erst nach gültigem integriertem Commit erfüllt, keine falsche Freigabe |
| T06 | Implement/Fix blocked, ungültige verschachtelte Antwort, Exit 0 ohne terminal event | kein PASS/Commit, korrekte Retry/Blockierung |
| T07 | Review false, missing passed, passed=true mit Findings/failed test, Verification fail | kein Publish, Fix nur bei fachlichem Fehler |
| T08 | Fix 1 bis max rounds, neuer Kandidat/Brain-Änderung | jeder SHA neu prüfen, exakt begrenzte Loops |
| T09 | Setup/Install/Netzfehler, Check-Timeout, Provider Auth | technischer Retry, kein fachlicher Rundenverbrauch |
| T10 | Rate/credit/unknown Limit, malformed reset, DST/Mitternacht, Fallback leer | persistente Timer, keine falschen Rechnungsclaims |
| T11 | Fallback/Resume Providerwechsel, falsche Session-ID, Modellcapability | keine falsche Wiederverwendung; neue Invocation |
| T12 | Dirty branch, parallel manuelles Commit, SHA zwischen Review/Publish | keine Überschreibung, Recovery |
| T13 | Reviewer verändert tracked Datei, Review-Worktree/Junction/Path escape, Git-Hook | kein ungeprüfter Publish, CLI-Rechte unverändert, C01 keine zusätzliche Sicherheitsgrenze |
| T14 | Kill vor/nach Claim, Start, Candidate-Commit, Review, FF, Push, Status/Kommentar | nachgewiesenes Ergebnis oder sichtbares unknown/Recovery; keine blinden Wiederholungen |
| T15 | Push fail oder Remote diverged | kein Force-Overwrite/Non-Fast-Forward, kein erneuter Agent, pending/blocked Publish |
| T16 | Board offline/pagination partial/permission change/stale transition/in-flight edit | keine Ready-Rücksetzung; erkannte stale Revision sperrt Promotion; beobachtete späte Konflikte sichtbar, unbeobachtete Rennen keine Garantie |
| T17 | Human Review und nächstes Ticket, original bleibt nach Bug in Human Review | keine automatische Abnahme, Bug gesondert, historischer SHA |
| T18 | Blocked eines Tickets, ganz anderer Run; unklarer Prozess am selben Repo | unabhängige weiter, unsicheres Repo quarantined |
| T19 | SQLite crash/lock/corrupt, unvollständiges Artifact/Outbox | fail closed, Recovery, kein erfundener Erfolg |
| T20 | Streaming SSE, Reconnect, UTF-8/ANSI/Secrets, Chat read-only | alle exponierten Events/Prompt nachvollziehbar, redacted, kein Send |
| T21 | Wizard: beide Connectoren, falsche IDs, fehlende Transition, falsches Repo | keine Aktivierung ohne validierte Zuordnung |
| T22 | Skill: Tool-Spy, Schema/Preview/Status, Teil-Write | keine Kontextreads, kein Publish ohne Zustimmung, ehrliche Fehler |
| T23 | Windows: Job Object/Kindprozesse, Sleep/Wake, File-Locks, Unicode/Spaces, Junctions, long paths | sicherer Stop, Resume, Cleanup; kein pauschales Skipping |
| T24 | Recovery: DB-Backup restore, alte App-Version/Schema, config edit mid-run | immutable Snapshots, nachvollziehbare Migration |
| T25 | E2E: Fake Board -> Ready -> Implement -> Verification + Review fail -> Fix -> neue Verification + Review pass -> Gate PASS -> Commit -> Human Review -> nächstes Ticket -> menschliches Done | exakt erwartete Historie und Branch; kein Agenten-Publish |
| T26 | Errors-only Doctor, keine Marker/Datei-/Remote-Änderung | Exit 0 bei PASS, nonzero bei Blocker, klare Diagnose |

## Testpyramide
- Unit: reine Transitions, Schema/Parser, Resolver, Error policy, Git/SHA-Invarianten, Reducer/Prompt-Builder.
- Integration: reale temporäre Git-Repos und SQLite; CLI-Fakes mit echten Prozessen; Mock-HTTP/gh/Jira; Failpoints.
- E2E: Backend + Frontend, echte Browserinteraktion mit Mock-Boards; Screenshot-/Accessibility-Checks, keine UI-Workflow-Duplikation.
- Windows CI: relevante Tests plattformneutral oder eigene Windows-Fixtures, explizit Tests gegen echte lokale CLI-Prozessverwaltung; Linux ergänzend, nicht Ersatz.
- Kontrollierte Live-Tests getrennt: minimale Sandbox-Boards, Credentials lokal, explizite Freigabe der Mutation; erst read-only Discovery, dann Issue/Status/Comment, danach je ein einfacher kontrollierter Codex/Claude-Run. Keine Live-Tests ohne Userfreigabe. Capability-Spikes vor Implementierungsfreigabe der betroffenen Module.

## Release-Gates
Alle Pflichtfälle bestanden, keine offenen relevanten CRITICAL/HIGH außer dokumentiert akzeptiertem C01; keine ignorierten relevanten Windows-Skips; UI E2E, Restore/Stop und realer isolierter Board/Provider-Smoke. Realer Skill Direct-Publish für GitHub Projects UND Jira Cloud im vorgesehenen ChatGPT Workspace zwingend nachgewiesen; ein unvollständiger Teilumfang darf nur als ausdrücklich beschränkter technischer Meilenstein, niemals als vollständiges Produkt-GO bezeichnet werden. Testberichte mit Count, Skips, Plattform, Fehler, Versionsstand; Mock und Live nicht vermischen.

## Zusätzliche Pflichtfälle v0.2 (Review-Findings)
| ID | Ergänzung | Erwartung / Ebene |
|---|---|---|
| T27 (H01/H02) | C1 FAIL, C2 direct child base PASS, leerer Nachweis-Commit, fremder Ref vor CAS, separater Checkout | C1 aus Zielref unerreichbar; genau reviewed SHA; CAS conflict ohne overwrite; real temp Git, Windows Spike |
| T28 (H03/H04) | Edit exakt zwischen read/write und read/promotion; unklarer Kommentar-/Create-Write ohne Marker | beobachteter Konflikt vor Promotion stoppt, nach Integration ohne Revert; unknown Recovery korrekt; Fake ohne erfundenes Remote-CAS |
| T29 (H05) | Cancel vor/nach Claim, während Start/Commit/Push; permanent push/sync fail; Mapping entfernt; paused Resume | kein unklarer Slot release; pausiertes Projekt, existing intent statt neuer Run; state model + recovery |
| T30 (H06) | 3 Result schemas, malformed nested, blocked fix, mixed technical+functional evidence, missing terminal, reviewer pass aber keine Verify | deterministic precedence, kein Publish bzw. kein Verbrauch Review-Runde |
| T31 (H07/M05) | No-op commit dependency, rewrite vs Revert + revoke, zwei Bug-Links, verfrühtes/withdrawn Done, Test-SHA erreichbar auch ohne Push | kein implizites Done, keine neue Freigabe ohne Beleg, historischer SHA/Toolchain/Checkprofile |
| T32 (H08/H09/M03) | zwei Memberships/Connectoren gleicher Tenant, Repo-Alias, A→B→A, Freitext-Edit, Ready→Open→Ready, Poll-Teilantwort | keine doppelte Ausführung, separate Beobachtungen, neue FIFO-Episode, stable identity |
| T33 (H10/M02) | echter ADF-/Markdown-Roundtrip, Body-Limits, Open creation/automation, unklarer create, serverseitig Statusfreigabe und Tool-Spy | Direct-Publish nur bei Nachweis, kein Kontext-Read, kein absichtliches premature Ready |
| T34 (H11/L02) | alte DB-Generation, newer Git/Board, fehlender Artifact, unzulässige SQLite-Version, low disk/slow SSE | keine Claims vor Abgleich, Recovery, keine Evidenzrotation vor Retention |
| T35 (M01/L01) | Providerwechsel, fehlendes fallback model, null/false/[], über cap, 1e999, 1.0, null/0 rounds | keine stille Vererbung/Kürzung, strikter Reject, provenance |
| T36 (M03/M04) | Credit Wait reboot, Session fehlt, Fallback erschöpft, Pause global/projekt, alte Finding → neuer Setup/Auth-Blocker | Budget und Slot persistent, aktuelle Ursache korrekt in UI/Board |
| T37 (M06) | fremde Origin/Host, abgelaufene Session/SSE, Secret-Testwert über raw/view/export/error | keine unautorisierte Ansicht, redigierte Anzeige, tatsächlicher CLI-Kontext ehrlich |
| T38 (C01) | CLI-Config/Auth unverändert, Approval required, Agent/Paketscript außerhalb Sandbox-Risiko dokumentiert | keine eigene Rechteänderung oder automatische bypassPermissions; kein Anspruch auf OS-Sicherheitsgrenze |

T27–T38 jeweils zuerst Domain-/Adaptertests, danach vollständige E2E-Abnahme. F1–F7 siehe 14; keine behauptete Live-Freigabe. 

## Zusätzliche Pflichtfälle v0.3 (zweites Review)
| ID | Szenario | Erwartung |
|---|---|---|
| T39 / N01 | Fetch remote ahead/divergent, Ready-Preflight, Crash vor/bei Base-Adopt | Zielref unverändert; Adoption nur autorisierte separate Aktion, Expected-Base CAS, kein Gate-PASS |
| T40 / N02 | Cancel/Pause vs Dispatch bei Claim/Start/Candidate/CAS/Push/Sync an jeder Failpoint-Grenze | revoked nie ausführen; dispatching reconcile; kein Deadlock, doppelter Start oder blindes Retry |
| T41 / N03 | Setup/Check parent beendet, child lebt; Timeout/Kill/Crash | P und L gehalten, kein S für Checks; kein Publish bis Prozessbaumende |
| T42 / N04 | Run completed, nächster Run aktiv, historischer Done-Konflikt/Reopen | aktiver Index unverändert, terminale Run-Zeile immutable; Abnahme unabhängig |
| T43 / N05 | zwei Bugs, alte Done-Evidenz, Reopen, umgehängter/gelöschter bug_of, doppelte/out-of-order Beobachtung, Manifestwechsel | neue Episode, alte Freigabe widerrufen, keine Akzeptanz ohne aktuelle vollständige Evidenz |
| T44 / N06 | 86400.00000000000000001, sub-ms 0.0001, 86399.999, exponent/overflow, niedrigere Projektcaps | exakt vor Float vergleichen, kein Runden, gleiche Regeln Skill/Engine |
| T45 / N07 | fake bare remote gleich SHA/Nachfolger/Vorfahre/divergent/gelöscht, verlorene Push-Antwort | Zielnachweis separat von Aktionsnachweis; kein Force-Overwrite/Neuanlegen; F2b |
| T46 / N08 | Timer alt, finite Deadline trotz Pause/Fallback/Reboot, Lease stale, cancel vor Dispatch, erschöpfte Kette | kein Start nach Deadline/ohne Guard, persistente Budgets, keine unendliche Schleife |
| T47 / N09 | Review false ohne Evidenz, whitespace, doppelte IDs, blocked ohne Gründe; gemischt technical+negative | technische Ablehnung ohne Rundenverbrauch, konkrete Blocker, gültige negative Evidenz erlaubt |
| T48 / N10 | Backup bei Auto-Push aus, Originalrepo entfernt, offline Restore in neues Repo, Bundle corrupt/missing | exakte Objekte/SHA/Parent/Tree verfügbar oder Quarantäne, keine Mutation Remote |
| T49 / N11 | result_version fehlt tatsächlich vs null in allen drei Rollen | beide getrennt abgelehnt |
| T50 / N12 | Skill nur ein Board erfolgreich, zweites nicht unterstützt | Teilmeilenstein, kein Produkt-GO; echter Publish beider Boards erforderlich |

Die Foundation-Proben zu T39–T42, T44 und T46 müssen vor Phase-1-Abnahme vorhanden sein; reale Git/Prozess-/Remote-Fixtures folgen in jeweils abhängiger Phase. Spezifikationsproben in checks sind kein Ersatz.

## Zusätzliche Pflichtfälle v0.4 (drittes Review)
| ID | Ergänzung | Erwartung / Ebene |
|---|---|---|
| T51 / V03-01 (T40) | Invalides Ready ohne Run, terminale Diagnose, historische Abnahme während neuer Run, Adopt-Base ohne Run, konkurrierende Membership-Aktionen, Publisher-Operation, Pause/Resume/Crash | aktionsspezifischer Owner-CAS, keinerlei fiktiver Run/Slot, terminale Zeile immutable, stale/unknown Guard, Projektlock nur Base-Aktion |
| T52 / V03-02 (T46) | Timer t=99, Deadline t=100, Slot frei t=101, reboot/pause, veraltete Timer; vor/nach Integration, bereits dispatched | CAS prüft now >= Deadline, kein neuer Start/Write, revoked oder reconcile; begrenzter expliziter Publish-Recovery ohne neuen Agent |
| T53 / V03-03 (T43) | Self-Link via Alias, A↔B, 3er Zyklus, simultane Edits, Zyklus durch Umhängen, valider Bug eines Bugs | graph-CAS verhindert Zyklus, alte Kante bleibt bei invalidem Edit, sichtbarer Konflikt und Propagation, gültige Kette abnehmbar |
| T54 / V03-04 (T45/F2b) | Remote-Ref nach Read vor Verbindungsaufbau gelöscht, fremder Update zwischen Beobachtung/Ref-Update, Expected-Old mismatch, non-ancestor | atomarer bestehender Ref-Guard, Branch gelöscht belassen, keine Fremdüberschreibung, Recovery ohne neuen Agent; Capability fehlt -> Auto-Push nicht aktiv |
| T55 / V03-05 (T43/F7) | Marker-Write lost, Done vor Marker, Done direkt nach Human-Review-Transition vor Readback/DB-Committierung, verlorener Readback, Actor unbekannt, Crash an allen Grenzen, Bugneuepisode | belegter Marker + Transition vor completed; frühes Done kein PASS; technische Evidenz sicher -> separate human_conflict/acceptance; sonst Recovery; keine automatische Done-Mutation |
| T56 / V03-06 (T30) | fehlendes Pflichtprofil, nur Setup, alle Checks optional/skipped/not_run, Review true, gültiger No-op/Doku-Check | keine Aktivierung/kein Claim ohne wirksamen Check; laufender Run ohne Evidence technical, kein Review-Rundenverbrauch; PASS nur >=1 tatsächlicher obligatorischer Check |
| T57 / V03-07 (T22/T44) | identisches Schema + alter Millisekunden-Validator, Release-Drift zwischen Preview/Create/Ready, Marker/Payload mismatch, beide Boards; alte Run-Snapshots | keine Writes ohne identischen Release/erneute Freigabe, bereits Open sichtbar, kein Kontextread; Engine separat Repository-/Graph-Resolver, alte Evidence interpretierbar |
| T58 / V03-08 | Skripte mit Windows-Standardencoding ohne -X utf8 und unter Linux | alle UTF-8-Eingaben explizit, kein Abbruch; tatsächliche Windows-Prüfung vor Foundation-Abnahme |

T51/T52/T53 (Domain/DB) und T58 sind Foundation-Abnahmen; T54 vor Phase 3 als F2b, T56 Workflow/Doctor, T55 vor Board-Abnahme als F7, T57 vor gemeinsamer Validator-/Skill-Freigabe. T01–T58 sind Soll-Tests; isolierte Spezifikationsproben kein Ersatz.

## Zusätzliche Pflichtfälle v0.5 (viertes Review)
| ID | Ergänzung | Erwartung / Ebene |
|---|---|---|
| T59 / V04-01 (T51) | gleiches kanonisches Issue auf A/B, Jira issueweiter unknown Write an A, Owner-Wechsel angefragt, B Ready, reboot, verspätete/duplizierte Antwort; GitHub membershipbezogener Write | Guard bleibt issueweit, kein neuer Claim/Ownerwechsel bis evidenzbasierter Abgleich; alter Intent nie auf B umadressiert; frische Freigabe und unabhängige Issues bleiben möglich |
| T60 / V04-02 (T52) | 3 definitiv nicht ausgeführte Claim-Dispatches über Neustart, Timer/Pause/Deadline vor erstem oder weiterem Versuch; letzter Erfolg innerhalb/nach Frist; unbekannter Ausgang, Diagnose scheitert, Ready bleibt | persistente Caps, keine 4. Aktion/kein Reset, geklärter erschöpfter Claim terminal + verbrauchte Episode + sichere Lease-Freigabe; kein Agent bei später Bestätigung; anderes Ready im gleichen Repo möglich; unknown hält Guards |
| T61 / V04-03 (T55/F7) | Done vor initialer Human-Review-Transition, keine historische Evidenz, falsche Korrektur nach Human Review, dann autorisierte Agent Review Rückkehr; alter Marker/unknown Write, Crash nach Korrektur | falscher Status/unklare Writes sperren; erst beweisbare Korrektur und frische Guards -> neuer Marker und ausschließlich ausstehender Sync, alter Run finalisiert, keine Agent/Commit/Done-Mutation |
| T62 / V04-04 (T57/F6) | zwei abhängige Drafts, tatsächlicher Vorgänger-Key erst nach Create, unknown Create/Attach, Resume, Open/Ready je Ticket, Versuch alte Freigabe zu verwenden | topologisch getrennte exakte Vorschauen, kein Placeholder/Body-Update/ungeklärtes Duplikat, keine Kontextsuche, echte Keys und ausdrückliche Freigabe, beide Boards |

T59/T60 Domain/DB vor Foundation-Abnahme, tatsächlicher Connector-Scope T59 in F4/F5; T61 Orakel vor F7, T62 vor F6-Integrationsdesign. Pflichtmatrix T01–T62. Keine rückwirkende Behauptung, diese Soll-Tests seien bereits implementiert.
