# Agentenvertrag für neues Orchestrator-V2-Repository (Entwurf)
Lies README und betroffene docs, insbesondere normative Verträge 03, 04, 05, 12 und 13. Anforderungen R01–R18 und Workflow-Gates sind bindend. Phase 0 ist Spezifikation, keine Produktionsfreigabe.

- Kein LLM innerhalb der Orchestrator-Steuerung. Keine KI-Entscheidungen für Validierung, Scheduler, Limits, Gate, Sync, Fehlerklassifikation.
- UI ausschließlich Präsentation und explizite Steuerbefehle; Workflow-Regeln an einer Stelle im Backend.
- Strict schema + semantic validation für Issues UND alle drei Agentenrollen. PASS nur bei EXAKTEM bool true, ohne Findings/failed tests und mit vollständiger Pflicht-Verification auf identischem Kandidaten.
- Keine Ticket-Promotion/Push ohne gültiges Gate. Initialisierung und explizit autorisierte Base-Adoption ausschließlich außerhalb Ticket-Runs gemäß 03. Nur exakt geprüften direkten Base-Nachfolger per CAS integrieren. Verwalteter Zielref nicht ausgecheckt; User-Checkout getrennt. Bestehende CLI-Berechtigungen respektieren; keine eigene OS-Sandbox (C01 akzeptiert). Keine automatischen Resets, Force-Pushes, ungeprüften Rebase oder Löschung fremder Daten.
- Persistiere Snapshots und externe Intents vor Nebenwirkung. Recovery fail closed: unknown ist kein Retry; Tests für Crash-Fenster und doppelte Events. Keine automatische Human-Abnahme.
- Keine untrusted Shell-Befehle, Pfade, Sandbox-Overrides oder Secrets aus Ticket übernehmen. Keine Zugangsdaten in Logs/Prompts; keine echten Boards/Provider ohne gesonderte Freigabe.
- Project Brain ist Coding-Agent-Kontext, Änderungen vor finalem Review; ChatGPT Skill darf weder Brain, Doku, Repo noch vorhandene Issues selbst recherchieren.
- Teste offline mit Fake-Providern/Boards und temporären Repos. Relevante Windows-Lücken offen ausweisen. Keine Produktivprojekte oder V1-Runtime-States verändern.
- Implementiere nur freigegebene Phase, keine Scope-Ausweitung. Dokumentiere Annahmen, Abweichungen, ausgeführte Tests und Einschränkungen.

V0.3: Fetch ausschließlich Tracking-Refs; autorisierte Base-Adoption außerhalb Runs nach 03. CAS prepared→dispatching atomar mit Control-/Run-Version und Ressourcen; Cancel kann prepared widerrufen. Kein Ende-Nachweis ohne gesamten Prozessbaum (auch Setup/Check). Terminale Runs nicht durch menschliche Abnahme ändern; Episode/SHA/Manifest/Evidenz getrennt. Exakte Dezimalvalidierung vor Float, Git-Objekte im Backup, kein vollständiges Produkt-GO ohne beide echten Skill-Publish-Nachweise.

V0.4: Dispatch nach Owner-Matrix 13, Deadline atomar bei Übernahme prüfen, keine künstlichen/terminal mutierten Runs. Bug-Abnahmegraph azyklisch, Pflichtmarker vor Human Review. Kein Auto-Push ohne atomaren Existing-Ref-CAS plus belegten Fast-forward; F2b. Keine leere Verification als PASS. Schema und semantischen Validator gemeinsam releasen/pinnen; C01 unverändert.

V0.5: Board-Action-Guard je kanonischer Issue-ID über Membership-/Owner-Wechsel halten; Claim separat finit (auch ohne Providerstart), geklärte Erschöpfung verbraucht Episode. Vorzeitig initiales Done ohne belegten Übergang nur nach autorisierter Agent-Review-Rückkehr und Abgleich bestehende Publikation fortsetzen. Skill-Batch topologisch, je tatsächlichem Payload neue Freigabe. Kein neuer Agent/Commit durch Recovery.
