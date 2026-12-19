# Orchestrator V2 – Phase 0
Stand: 19.12.2026 · Technische Spezifikation v0.5 · Review/Freigabe ausstehend

Eigenständige lokale Windows-Anwendung. Dieses Paket enthält ausschließlich Spezifikation, Schemata, Beispiele und Testnachweise; keine produktive Engine, keine Zugangsdaten, keinen installierten Skill, keine Migration. V1 und Versionen 0.1/0.2/0.3/0.4 bleiben unverändert.

## Lesereihenfolge
1. [V1-Analyse](docs/00_V1_ANALYSE.md)
2. [Anforderungen](docs/01_REQUIREMENTS.md)
3. [Architektur](docs/02_ARCHITECTURE.md)
4. [Workflow und Recovery](docs/03_WORKFLOW.md)
5. [Issue-Vertrag](docs/04_ISSUE_CONTRACT.md) und [Issue-Schema](schemas/issue.schema.json)
6. [Datenmodell](docs/05_DATA_MODEL.md)
7. [UI](docs/06_UI_CONCEPT.md)
8. [ChatGPT-Skill](docs/07_CHATGPT_SKILL.md)
9. [Teststrategie](docs/08_TEST_STRATEGY.md)
10. [Implementierungsplan](docs/09_IMPLEMENTATION_PLAN.md)
11. [V1-Testnachweis](docs/10_V1_TESTNACHWEIS.md)
12. [Review-Findings und Entscheidungen](docs/11_REVIEW_DISPOSITION.md)
13. [Normativer Ergebnis-/Gate-Vertrag](docs/12_AGENT_RESULT_CONTRACT.md), [Übergänge und Ressourcen](docs/13_STATE_TRANSITIONS.md), [Phase 0.5](docs/14_FEASIBILITY.md)
14. [V0.5-Validierungsnachweis](docs/15_SPEC_VALIDATION.md), [AGENTS.md](AGENTS.md)

15. [Zweites Review – N01 bis N12](docs/16_FOLLOWUP_REVIEW_DISPOSITION.md)

16. [Drittes Review – acht Findings](docs/17_V03_REVIEW_DISPOSITION.md)

17. [Viertes Review – vier Findings](docs/18_V04_REVIEW_DISPOSITION.md)
18. [Schritt-für-Schritt-Implementierungsplan mit Arbeitsaufträgen](docs/19_EXECUTION_BACKLOG.md)

## Änderungen gegenüber 0.4
- Kanonischer Issue-Guard über Membership-/Owner-Wechsel hinweg; Claim-Retries endlich und persistent.
- Expliziter initialer Human-Review-Recovery-Pfad; gestufte Skill-Batches mit tatsächlichen Vorgänger-IDs.
- T59–T62, zusätzliche illustrative Proben, detaillierter Implementierungsbacklog und Phasen-Gates.
- Nächste freizugebende Schritte: P00 und F1a. Gesamtarchitektur unverändert; F1/F2 vor Foundation.

## Änderungen gegenüber 0.3 (historisch)
- Aktionsspezifische Dispatch-Guards und Deadline-Prüfung bei Übernahme.
- Azyklischer Bug-Abnahmegraph, Pflichtmarker vor Human Review und durable Release-Records.
- Existing-Ref-CAS und Fast-forward für Auto-Push, mindestens ein wirksamer unabhängiger Pflichtcheck.
- Gemeinsamer versionierter Validator-Release, UTF-8-Korrektur, Pflichtfälle T51–T58.
- Phase 0.5 kann isoliert beginnen; F1/F2 und weitere Machbarkeitsnachweise weiterhin ausstehend.

## Änderungen gegenüber 0.2 (historisch)
- Fetch-only und explizite Base-Adoption; atomarer Dispatch/Cancel, Prozessnachweis auch für Checks.
- Separate Abnahmeepisoden und immutable Run-Historie, Bug-/SHA-/Manifest-Evidenz.
- Exakte Dezimal-Caps, finite Retry-/Fallback-Deadlines, strengere Ergebnisverträge.
- Push-Zielnachweis getrennt von Aktion, vollständige Git-Backups, beide Skill-Publish-Wege als Pflicht.
- Neue Pflichtfälle T39–T50 und F2b; 66 Struktur- und 19 illustrative Vertragsproben bestanden. F1/F2 und F2b sowie alle Live-Spikes noch ausstehend.

## Änderungen gegenüber 0.1 (historisch)
- C01 ausdrücklich vom User akzeptiert: Native CLI-Einstellungen und vorhandene Benutzerrechte, keine zusätzliche OS-Sandbox, kein separater Account/WSL/VM. Keine eigenmächtige Absenkung der CLI-Schutzregeln. Worktrees sind keine Sicherheitsgrenze.
- Verwaltetes lokales Git-Repository mit separatem Benutzer-Checkout; genau ein geprüfter direkter Nachfolger des Base-Commits (auch leerer Nachweis-Commit). Kein PR.
- Ein führendes Board je Issue. Kein gespiegeltes GitHub/Jira-Ticket. Board-Rennen sind nicht atomar vermeidbar; erkannte Konflikte werden ausgesetzt, niemals still zurückgeschrieben.
- Push oder Sync dauerhaft gestört: Projekt pausieren, bis Ursache behoben ist. Kein erneuter Agentenlauf nach bereits belegter Integration.
- Verknüpftes Bug-Ticket, Original in Human Review belassen, keine zusätzliche Ablehnungsspalte. Done ausschließlich durch Menschen.
- Jira Cloud, einheitliches Issue-Schema v2, optionaler Fallback. ChatGPT-Publish bleibt verbindlich, technischer Zugriff in Phase 0.5 nachweisen.
- Neue normative Ergebnisschemas, Recovery-Zustandsmatrix, konkrete Abschluss- und Retry-Verträge.

Spezifikationskorrekturen sind nicht gleichbedeutend mit implementierten oder live verifizierten Fixes. C01 bleibt akzeptiertes Restrisiko; externe Verträge und tatsächliches Windows-Verhalten sind offen. Keine Produktionsfreigabe. Phase 1 erst nach Review und den definierten frühen Foundation-Spikes; Board-/Skill-Nachweise sind Gate für die jeweils abhängigen Integrationsphasen, keine Voraussetzung für rein isolierte Domain-/DB-Arbeit.
