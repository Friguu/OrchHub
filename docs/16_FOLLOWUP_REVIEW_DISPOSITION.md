# Zweites Codex-Review – Disposition v0.3
Quelle: Review zur technischen Spezifikation v0.2 vom 19.12.2026. Alle zwölf neuen Findings sind normativ eingearbeitet. Das bedeutet **Spezifikationskorrektur**, weder implementierter Fix noch bestandener Feasibility-Spike.

| ID / Schwere | Auflösung | Vertrag / verpflichtende Abnahme |
|---|---|---|
| N01 HIGH | Fetch nur Tracking-/isolierte Refs; separat autorisierte Initialisierung/Base-Adoption mit Expected-Base-CAS, niemals als Claim oder Gate | 03, 13, AGENTS, F2/T39 |
| N02 HIGH | action_intents eigenständig; prepared widerrufbar, CAS auf dispatching atomar mit State/Control/Lease/Timer; spät bestätigte Aktionen reconcile; explizites pushing | 05, 13, T40 |
| N03 HIGH | Process-Guard für Provider, Setup, Check samt Kindprozessen; Guard/Lease bleiben bis belegtem Ende; kein Provider-Slot für Verification | 05, 13, F3/T41 |
| N04 HIGH | Positivliste aktiver Run-States; completed/blocked/cancelled unveränderlich; Human-Abnahme unabhängig, ohne Run-Slot/Lease | 03, 05, 13, T42 |
| N05 HIGH | aktuelle Abnahmeepisode an Issue/Membership, Test-SHA, Manifest und Bug-Evidenz gebunden, alte Done-Evidenz entwertet; explizite Link-Konflikte und Korrektur | 03, 05, 13, F7/T43 |
| N06 MEDIUM | exakte Dezimaltokens vor Float gegen Caps; ganzzahlige Millisekunden, keine Rundung; gemeinsame Skill/Engine-Regel | 04, 07, T44 |
| N07 MEDIUM | eigener lokaler Push-Spike; beobachtetes Remote-Ziel vs tatsächliche Push-Aktion getrennt, kein Force und kein blindes Retry | 03, 05, 14, F2b/T45 |
| N08 MEDIUM | explizite Fallback-/Timer-Transitionen, persistierte absolute Deadline, Guard-/Control-Version, finite Budgets, Recovery vor Lease-Reacquire | 13, T46 |
| N09 MEDIUM | nichtleere strukturierte Evidenz/Blockierungsgrund, unique Finding-IDs nach Trim, negative Review-Evidenz erforderlich; ungültig = technical, kein Review-Rundenverbrauch | 12, 3 Result-Schemata, T47 |
| N10 MEDIUM | selbstenthaltende Git-Bundles und Objektverifikation zusätzlich zu DB/Artefakten/Ref-Inventar, Offline-Restore bei Auto-Push aus | 05, 14, F1/T48 |
| N11 LOW | missing result_version separat von explizitem null für alle drei Rollen geprüft | checks/validate_schemas.py, T49 |
| N12 LOW | vollständiges Produkt-GO nur mit realem Skill Direct-Publish beider Boards, Teilmeilenstein ausdrücklich davon getrennt | 07, 08, 09, 14, F6/T50 |

## Phasengates und Restrisiken
- Phase 0.5: isolierte Spikes können nach Review der v0.3 beginnen; externe Aufrufe/Writes separat autorisieren.
- Phase 1: vorher V0.3 reviewen, F1 (tatsächlich gelinktes SQLite >=3.51.3; Review-Rechner meldete 3.50.4) und F2 (lokales Git) bestehen. Foundation muss N01–N04/N06/N08 als verbindliche Verträge umsetzen und testen. Kein automatischer GO anhand dieser Dokumente.
- Phase 3: zusätzlich F2b (lokales Remote) vor Beginn; vor Phase 4 F4/F5/F7 und betroffene F6-Designentscheidung, beide Publish-Belege spätestens vor Skill-Abnahme.
- C01 bleibt ausdrücklich akzeptiertes Risiko des Users. Keine zusätzliche OS-Isolation; vorhandene CLI-Konfiguration unverändert. Prozess- und Git-Guards sind Betriebsinvarianten, keine Sandbox.
- Kein Versprechen atomarer Transaktionen zwischen Board, Git und lokaler DB; erkannte Konflikte werden ausgesetzt. Keine versteckte KI in Steuerung, kein UI-Done, keine Kontextrecherche im Skill.
- Neue technische Festlegungen dieser Revision (zur Review-Freigabe): Millisekundenauflösung und Zahlentoken-Caps, Git-Bundles als vollständige lokale Objekt-Sicherung, separate auditierte Base-Adoption, Remote-Containment kann Push-Ziel ohne Aktionsnachweis erfüllen, 24h absolute Limit-Deadline als konfigurierbarer Vorschlagsdefault.


Historischer v0.3-Stand: Drittes Review bewertet N02/N05/N07/N08 als teilweise adressiert; v0.4 korrigiert diese Detailverträge und die vier weiteren Befunde. Siehe 17_V03_REVIEW_DISPOSITION.md. Praktische Nachweise bleiben offen.
