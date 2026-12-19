# Implementierungsplan v0.5
Keine Produktion vor Freigabe. Neues Repository; keine produktive Mutation in Phasen 0–7. Jede Phase endet mit Review und objektivem Testbericht. Normative Verträge 03, 04, 05, 12, 13; Tests in 08, Machbarkeit 14.

| Phase | Deliverables | Exit-Kriterien (nur verfügbare Schicht) |
|---|---|---|
| 0 Spezifikation | v0.5, Schemata, Zustands-/Recovery-Vertrag, Findings | User-/Review-Freigabe; C01 als akzeptiert, nicht fixed |
| 0.5 Feasibility | F1/F2 vor Foundation; F2b vor Phase 3; F3–F7 früh und vor abhängigen Phasen | dokumentierte PASS/FAIL/UNKNOWN; keine Produktivmutationen |
| 1 Foundation | Python/TS Repo, domain transitions, JSON schema + strict parser, SQLite migrations, event journal, leases, Config/Resolver | Schema/semantic unit T01/T02; state/CAS/lease invariants und mock events T03–T05; DB unit/integration T19/T24; Foundation-Teil von T39–T42/T44/T46, T51–T53, T58–T60 (Bug-Graph, Owner, Deadline, UTF-8); keine echten Adapter nötig |
| 2 Provider | Codex/Claude adapter, process manager, prompt bundle, structured result, recordings, limits | T06/T10/T11, T20 Aufnahme/Eventvertrag ohne Browser, T23 Prozessfixtures; F3 |
| 3 Workflow/Git | scheduler, Worktrees, single-parent candidate/gate, setup/check profile, Fix-loop, publish intents/optional push, Brain | T05–T15/T18 mit Fake-Boards/Providern + temporärem realem Git; Workflow-Kern T25 (mock connector), F2 und F2b vor Phase 3; T54/T56; Remote-CAS-Capability vor Auto-Push-Aktivierung |
| 4 Board | common contract + GitHub/Jira, pagination/status mapping, claim/outbox/conflict policy | T03/T14/T16/T17/T21 auf Adapter-Ebene; F4/F5/F7, T53 Board-Teil/T55/T59/T61, F6 Designentscheidung vor betroffenem Integrationsdesign; kontrollierte Sandbox-Tests separat |
| 5 UI | web app, wizard, project/ticket/session views, controls, health, SSE | T20/T21/T26 End-to-End UI + Mock-Boards, Access-/Session-/SSE-Tests |
| 6 Skill | ChatGPT Skill nach skill-creator Vorgaben, schema release, validation and publishing contract | T22/T57/T62, F6 beide Sandbox-Publish-Wege verifiziert, keine Kontextreads |
| 7 Stabilisierung | Windows packaging/Start/Stop, backups, Recovery, controlled live probes | T01–T62 vollständig in anwendbaren Schichten; echte Windows-Tests und beide CLI/Board-Sandbox-Smokes |
| 8 Rollout | User-Doku, neues Testprojekt, Pilot, Migration separat planen | Pilot kontrolliert bestanden, Userfreigabe; V1 bleibt unverändert |

Jede Phase: keine offenen relevanten CRITICAL/HIGH außer dokumentierter Risikoakzeptanz C01; kein stilles Überspringen fachlicher Gates. Kein allgemeines Phase-1-NO-GO nur weil späterer Skill-Spike noch offen ist; keine Integration auf unbestätigten externen Fähigkeiten. Bei einem fehlgeschlagenen Spike Architekturentscheidung/Vertrag aktualisieren und Review, nicht auf Vermutungen implementieren. Produktfreigabe erst alle notwendigen externen Nachweise und Windows-Tests erfolgreich, einschließlich tatsächlichem Direct-Publish auf beiden Boards durch den Skill. Teilfreigabe ist nur ein explizit beschränkter technischer Meilenstein, kein Produkt-GO. N01–N04/N06/N08 sind Foundation-Verträge; die zugehörigen Reducer-/DB-/Parser-Tests vor Foundation-Abnahme, Adapter-/Git-Probes vor jeweiliger Phase.

V0.4: V03-01/02/03 und UTF-8 vor Foundation-Abnahme, normative Guard-/Graph-Regeln vor Phase-1-Start; V03-04/06 vor Phase 3; V03-05 vor Phase 4; V03-07 als Release-Modell ab Foundation/Validator-Design und vor gemeinsamem Engine-/Publisher-Release, spätestens Phase 6. Kein neuer Architekturentwurf. Phase 0.5 parallel nach isoliertem Spike-Vertrag; Phase 1 erst nach Review/F1/F2-Freigabe.


V0.5: V04-01/V04-02 vor Foundation als verbindliche DB-/Reducer-Regeln und T59/T60; V04-03 vor F7/Phase 4, V04-04 vor F6-Integrationsdesign/Phase 6. Detaillierte nacheinander freizugebende Arbeitspakete, Abhängigkeiten, Tests und Übergabecheckliste: [19_EXECUTION_BACKLOG.md](19_EXECUTION_BACKLOG.md). Dieser Backlog konkretisiert den Plan, 03–05/12–13 bleiben normativ. Nicht automatisch alle Phasen starten.
