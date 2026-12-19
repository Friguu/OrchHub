# V1-Testnachweis
Ausführung in isolierter Quellkopie auf Linux/Python 3.12 mit jsonschema, Fake-Providern und temporären Repos; ausführbare Bits der Fake-Skripte nur in Kopie gesetzt. Kein reales Board, kein echter Agent, keine Originalstates. Projektverzeichnis absichtlich nicht extrahiert.

Befehl: python -m unittest discover -s tests -q
Ergebnis: 206 in 36.675 s, 200 ohne gemeldeten Fehler, 1 Failure, 5 Errors. **Kein grüner Gesamtlauf.**
- test_battle_recheck_queue_keeps_original_fingerprints_and_installs_in_isolation und test_pending_battle_rechecks_keep_historical_findings_without_phantom_rounds: Projektfixtures nicht kopiert.
- test_project_brain_docs_and_planner_rules_are_present: test erwartet AGENTS.md und agents.md; Archiv enthält nur AGENTS.md. Case-sensitive Linux-Dateisystem.
- test_dependencies_work_across_repositories_and_handoff_contains_result und test_role_output_schema_is_forwarded_to_codex_cli: negatives Review aus Fake-Provider führt richtigerweise zu fehlgeschlagenem Gate ohne Review-Loop; Fixture/Erwartung untersuchen, nicht Gate lockern. 
- test_refresh_morning_brief_survives_transient_windows_read_lock: emuliert Windows os.name auf Linux; erwartete 3 os.replace-Aufrufe, beobachtet 0. Ursache nicht abschließend untersucht; tatsächliches Windows-Verhalten nicht verifiziert.
- Gezielter In-Memory-Nachweis: _structured_output_error('implement', {'status':'completed','summary':None,'changed_files':False,'tests':{},'open_points':3}) liefert None; unvollständige Typprüfung bestätigt. Zweiter In-Memory-Nachweis: apply_outcome für eine schema-valide Implementierungsantwort mit status=blocked ergibt agent_done. Keine Git-Mutation im Nachweis; eine nachfolgende Finalisierung wäre im regulären Runner erreichbar. Beide fehlgeschlagenen Review-Fixtures planen ["ok","ok"], Fake-Codex erwartet für positives Review ausdrücklich review_pass.

V2 muss neue plattformunabhängige Fixtures nutzen und relevante Windows-Tests durchführen. Testlauf ist Baseline, keine pauschale V1-Freigabe oder Aufforderung, aktive V1-Projekte zu verändern.

## Historischer V2-Schema-Entwurf v0.1
Draft202012Validator.check_schema erfolgreich; beide Markdown-Beispiele validiert. Neun Negativproben abgewiesen: unbekanntes Feld, V1-Version, Repository-Pfad, freier Verification-Befehl, auto_commit-Override, unbekannter Provider, Review-Budget 0 (JSON-null war in v0.1 nicht getestet), falscher Prioritätstyp, leere Akzeptanzkriterien. Nur strukturelle Validierung geprüft; Parser/Semantik/Connectoren sind noch nicht implementiert.
