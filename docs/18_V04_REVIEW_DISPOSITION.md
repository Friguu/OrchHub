# Viertes Codex-Review – Disposition v0.5
Review vom 19.12.2026 zur v0.4: 0 CRITICAL, 2 HIGH, 2 MEDIUM. Alle vier neuen Findings in den Verträgen adressiert, Implementierung/Feasibility noch nicht durchgeführt.

| Finding | Auflösung | Vertrag / Soll-Abnahme |
|---|---|---|
| V04-01 HIGH (V03-01/N02) | Konservativer kanonischer Issue-Action-Guard für alle lokalen Board-Writes, ursprünglicher Mutationsscope/Owner-Version/Remote-ID bleibt gespeichert. Owner-Wechsel erst nach endgültigem Abgleich, kein neuer Claim über B während unknown von A. | 03/05/13, T59, F4/F5 |
| V04-02 HIGH (N08) | Separates persistentes Claim-Budget inkl. atomarer Zählung, absoluter Deadline und finite Retry-Transitionen. Geklärte Erschöpfung beendet Run, verbraucht Episode und gibt Lease frei; Diagnose separat. Unknown hält Guards. | 03/05/13, T60 |
| V04-03 MEDIUM (V03-05/N05) | Unbelegter initialer Übergang: geklärte Writes, autorisierte Rückkehr zu Agent Review, frische Guards, neuer Marker und bounded Sync-Recovery des bereits integrierten Runs. Späterer reiner menschlicher Konflikt: Human Review. | 03/13, T61, F7 |
| V04-04 MEDIUM | Topologisch gestufte vollständige Vorschau und explizite Freigabe je Ticket nach bestätigtem echten Vorgänger-Key. Unknown stoppt abhängige Drafts; kein Body-Update, keine fremden Kontextreads. | 04/07, T62, F6 |

Die vier Verträge konkretisieren bestehende Architektur. N02/N05/N08 und V03-01/V03-05 sind damit auf Spezifikationsebene adressiert, nicht als technisch nachgewiesen behauptet. N07 bleibt adressiert; voriger Review bestätigte lokalen Teilnachweis zum Git-Lease, nicht vollständiges F2b. Voriger Windows-Review: 114/114 Proben, CP1252, UTF-8-Fix belegt; SQLite 3.50.4 unter Minimum 3.51.3. C01 bleibt akzeptiert, keine eigenen OS-Sandboxing-Maßnahmen.

Neue technische Defaults zur Freigabe: Claim 3 Attempts, Deadline 300 s, Backoff 10/20 s, pro Projekt konfigurierbar; jeder beanspruchte Claim-Dispatch zählt auch nach Crash. Konservativ issueweiter Guard auch für GitHub-Item-Writes (weniger Parallelität nur am selben Issue). Initiale Korrektur reserviert frischen Marker/Episode. Keine neuen fachlichen Entscheidungen zu Agenten, Boards oder Skill-Kontext. Phase 0.5 darf isoliert beginnen; Phase 1 erst nach F1/F2 und Freigabe der v0.5-Foundation-Verträge. Keine weitere breite Architekturrevision als Voraussetzung empfohlen.
