# Validierungsnachweis v0.5
Tatsächlich offline ausgeführt in isolierter Linux-Umgebung:
- python checks/validate_schemas.py: 66/66 Strukturproben erfolgreich (4 Meta-Schemata, 2 Markdown-Beispiele, Issue- und drei Result-Schemata; keine Änderung der Payload-Schemata gegenüber v0.4). Protokoll checks/schema-validation.log.
- python checks/validate_contract_probes.py: 19/19 illustrative Vertragsproben erfolgreich. Protokoll checks/contract-probes.log.
- python checks/validate_v04_probes.py: 29/29 illustrative Vertragsproben erfolgreich. Protokoll checks/v04-probes.log.
- python checks/validate_v05_probes.py: 24/24 neue illustrative Vertragsproben erfolgreich (Issue-Guard/Handover 7, persistente Claim-Caps/Deadline 9, Recovery-Korrektur 4, gestufte Drafts 4). Protokoll checks/v05-probes.log.
- Insgesamt 138 Spezifikationsproben, keine produktiven Reducer-/DB-Migrations-/Concurrency-/Remote-Implementierungstests. T01–T62 sind Soll-Tests der späteren Implementierung, nicht als bestanden behauptet. Keine Phase-0.5-Spikes, keine realen Provider, Board-Mutationen, Git-Promotion/Push oder Windows-Prozessnachweise in dieser Revision.
- Voriger Codex-Review meldete 114/114 Proben unter Windows/CP1252 ohne UTF-8-Laufzeitflag und lokalen Git-Lease-Teilnachweis (Lösch-/Update-Rennen), nicht vollständiges F2b. Neuer v0.5-Testlauf auf Windows noch ausstehend; dort frühere SQLite-Runtime 3.50.4 unter gefordertem Minimum 3.51.3. F1/F2/F2b/F3–F7 ausstehend.
- Alle vier Findings einzeln in 18 erfasst; frühere Dispositionen 11/16/17 historisch erhalten. Keine Änderung V1, keine erneute V1-Testausführung, keine produktiven V2-Runs. C01 bleibt akzeptiertes Risiko.
- Ausführungsplan 19 ist ein Arbeitsplan mit noch offenen Aufgaben; kein Implementierungsschritt ist freigegeben oder ausgeführt.
