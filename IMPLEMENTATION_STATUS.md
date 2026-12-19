# Implementierungsstatus Orchestrator V2

Stand 19.12.2026 · Technische Spezifikation v0.5 · Phase 0

**Aktuelles Arbeitspaket P00 (`REVIEW`) · READY FOR REVIEW**

Die V2-Baseline liegt zur unabhängigen Prüfung vor. Abnahme und erster Commit stehen aus. F1a ist als nächstes Paket geplant und setzt die P00-Abnahme, den dokumentierten Baseline-Commit und eine ausdrückliche Freigabe voraus. Der verbindliche Ablauf steht im [Ausführungsbacklog](docs/19_EXECUTION_BACKLOG.md).

## Git-Ausgangsstand und Reviewumfang

| Merkmal | Befund |
| --- | --- |
| Repository | `H:\OrchHub\OrchHub`, eigene `.git`-Metadaten und V2-Spezifikationsbestand |
| Branch | `main` (`refs/heads/main`) |
| Baseline-HEAD | Nicht vorhanden. `git rev-parse --verify --quiet HEAD` lieferte Exitcode 1. |
| Ergebnis-HEAD | Nicht vorhanden. Der erste Commit erfordert ausdrückliche Freigabe. |
| Ausgangsbestand | 37 ungetrackte Dateien mit leerem Git-Index. `AGENTS.md` und `README.md`, 21 Dateien in `docs/`, vier Prüfscripte und vier historische Logs in `checks/`, zwei Beispiele in `examples/` sowie vier Schemata in `schemas/`. |
| Stand zur Prüfung | 40 ungetrackte Dateien mit leerem Git-Index. Zu den 37 vorhandenen Dateien kommen `.gitignore`, `requirements-spec.txt` und `IMPLEMENTATION_STATUS.md`. Dateihashes der 37 vorhandenen Dateien stimmen vor und nach P00 überein. |

Alle 40 ungetrackten Dateien bilden den Reviewumfang, da ein Vorgänger-Commit als Diff-Basis fehlt. `git status --porcelain=v1 --branch --untracked-files=all` zeigt den vollständigen sichtbaren Bestand. `.venv-spec/` und `.spike-tmp/` sind lokale, ignorierte Verzeichnisse. `origin/main` ist lokal ohne Tracking-Ref.

| Paket-ID | Status | Baseline-HEAD | Ergebnis-HEAD | Evidenzpfad | Offene Findings | Freigabe/Datum | Nächster freigegebener Schritt |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P00 | REVIEW | Kein Commit | Ausstehend | [Prüfnachweise](#nachweise) | Kein technischer P00-Blocker. Unabhängiger Review und Baseline-Commit offen. | P00 und lokale Prüfabhängigkeit freigegeben, dokumentiert am 19.12.2026. Abnahme offen. | Ausstehend. Als Nächstes geplant ist F1a. |

## Nachweise

Windows x64, Python 3.13.14, Locale-Encoding CP1252. Der Testlauf vom 19.12.2026 nutzte `H:\OrchHub\OrchHub\.venv-spec\Scripts\python.exe` ohne zusätzliches UTF-8-Laufzeitflag. Die Umgebung schließt globale Site-Packages aus. `pip check` meldete `No broken requirements found.`

```powershell
python -m venv .venv-spec
.\.venv-spec\Scripts\python.exe -m pip --isolated --require-virtualenv --disable-pip-version-check --no-cache-dir install -r requirements-spec.txt
.\.venv-spec\Scripts\python.exe -m pip --disable-pip-version-check check
```

`requirements-spec.txt` pinnt `jsonschema==4.26.0`. Im Lauf aufgelöste Abhängigkeiten waren `attrs==26.1.0`, `jsonschema-specifications==2025.9.1`, `referencing==0.37.0` und `rpds-py==2026.9.1`. Die Versionsangaben der transitiven Pakete dokumentieren den Prüflauf.

| Ausgeführter Befehl | Exitcode | Proben bestanden | Ergebnis |
| --- | --- | --- | --- |
| `.\.venv-spec\Scripts\python.exe checks/validate_schemas.py` | 0 | 66/66 | PASS |
| `.\.venv-spec\Scripts\python.exe checks/validate_contract_probes.py` | 0 | 19/19 | PASS |
| `.\.venv-spec\Scripts\python.exe checks/validate_v04_probes.py` | 0 | 29/29 | PASS |
| `.\.venv-spec\Scripts\python.exe checks/validate_v05_probes.py` | 0 | 24/24 | PASS |
| **Gesamt** | | **138/138** | **PASS, 0 Skips** |

Die Zählung der `PASS`-Zeilen stimmt je Script mit dem [v0.5-Sollstand](docs/15_SPEC_VALIDATION.md) überein. Die vier vorhandenen Logs unter `checks/` dokumentieren die historischen Läufe. Der aktuelle Windows-Lauf ist in der Tabelle oben protokolliert.

Die Bestandsprüfung bestätigte die Dokumente 00–19, die normativen Verträge 03, 04, 05, 12 und 13, R01–R18 sowie alle 23 ursprünglichen lokalen Markdown-Verlinkungen. Die Pflichtmatrix enthält genau eine Definition mit Szenario und Erwartung für jede ID von T01 bis T62. Die Pflichtfallnachweise folgen in den jeweiligen Implementierungsphasen. [Teststrategie](docs/08_TEST_STRATEGY.md)

## Temporäre Spike-Verzeichnisse

Für spätere, separat freizugebende Spikes liegen unter `.spike-tmp/` die leeren Verzeichnisse `F1b`, `F2`, `F2b`, `F3`, `F4`, `F5`, `F6` und `F7`. Die P00-Einrichtung verwendet je Paket ein eigenes Verzeichnis für temporäre Repos, Datenbanken und Artefakte. Git ignoriert den gesamten Bereich. Bei einer frischen Arbeitskopie lassen sich die leeren Verzeichnisse so wieder anlegen.

```powershell
'F1b', 'F2', 'F2b', 'F3', 'F4', 'F5', 'F6', 'F7' | ForEach-Object {
    New-Item -ItemType Directory -Force -Path (Join-Path '.spike-tmp' $_) | Out-Null
}
```

## Arbeitspakete und Abhängigkeiten

Jedes Paket setzt die Erfüllung seiner Voraussetzungen, ein separates Review vor der Abnahme und eine ausdrückliche Freigabe für den nächsten Start voraus. Die Paket- und Gate-Namen folgen dem [Ausführungsbacklog](docs/19_EXECUTION_BACKLOG.md).

| Paket-ID | Arbeitspaket | Status | Voraussetzungen und Freigaben |
| --- | --- | --- | --- |
| P00 | Repository und Spezifikationsbaseline | REVIEW | P00-Auftrag und lokale Spezifikationsabhängigkeit freigegeben. Unabhängiger Review und Freigabe des Baseline-Commits offen. |
| F1a | Windows-Runtime-Inventar | NOT_STARTED | P00-Abnahme und Baseline-Commit. Eigene Freigabe. Gelinktes SQLite ab 3.51.3 nachweisen. |
| F1b | SQLite, Backup und Restore | NOT_STARTED | F1a PASS |
| F2 | Lokale Git-Promotion und Base-Adoption | NOT_STARTED | P00. Bei blockiertem F1a nur mit ausdrücklicher Freigabe vorziehen und isoliert ausführen. |
| F3 | Windows-Prozessbaum und Provider-Fähigkeiten | NOT_STARTED | P00. Reale Modell-Smokes gesondert freigeben. |
| F2b | Existing-Ref-CAS am temporären Remote | NOT_STARTED | F2 PASS |
| F4 | GitHub Projects und Remote-Fähigkeiten | NOT_STARTED | P00 und gesonderte Sandbox-Freigabe |
| F5 | Jira Cloud und Issue-Scope | NOT_STARTED | P00 und gesonderte Sandbox-Freigabe |
| F7 | Human-Review- und Done-Evidenz | NOT_STARTED | Erkenntnisse aus F4/F5 und Sandbox-Freigabe |
| F6 | Skill-Publish in beiden Boards | NOT_STARTED | P00 und gesonderte Freigabe für den ChatGPT-Workspace. Vor betroffenem Connector-/Publisherdesign. |
| A01 | Anwendungsskelett und Toolchain | NOT_STARTED | G0 |
| A02 | Domänentypen und Zustandsverträge | NOT_STARTED | A01 |
| A03 | Parser, Schema-Registry und Validator-Release | NOT_STARTED | A02 |
| A04 | SQLite-Persistenz, Guards und Outbox | NOT_STARTED | A02 und A03 |
| A05 | Dispatch-Reducer und Claim-Budgets | NOT_STARTED | A04 |
| A06 | Fake-Verträge, Scheduler und Doctor | NOT_STARTED | A05 |
| B01 | Windows-Prozessmanager | NOT_STARTED | G1 und F3 PASS |
| B02 | Codex-CLI-Adapter | NOT_STARTED | B01. Reale Smokes gesondert freigeben. |
| B03 | Claude-CLI-Adapter | NOT_STARTED | B01 und gemeinsamer Vertrag aus B02 |
| B04 | Invocation-Evidenz und Retry-Klassifikation | NOT_STARTED | B02 und B03 |
| W01 | Verwaltetes Repo und Worktrees | NOT_STARTED | G2, F2 und F2b PASS |
| W02 | Verification und Review/Fix-Auswertung | NOT_STARTED | W01 und B04 |
| W03 | CAS-Promotion, Push und Reconciliation | NOT_STARTED | W01 und W02 |
| W04 | Workflow-E2E mit Fakes | NOT_STARTED | W03, A06 und B04 |
| D01 | Gemeinsamer Board-Connector | NOT_STARTED | G3 und F4/F5/F7 PASS. F6-Designentscheidung vor betroffenem Teil. |
| D02 | GitHub-Projects-Adapter | NOT_STARTED | D01 und F4 |
| D03 | Jira-Cloud-Adapter | NOT_STARTED | D01 und F5 |
| D04 | Human Review und Bug-Abnahme | NOT_STARTED | D02, D03 und F7 |
| D05 | Board-Integrationstests | NOT_STARTED | D04 und W04. Echte Sandbox-Nachweise nach Freigabe. |
| E01 | Loopback-API und Ereignisstream | NOT_STARTED | G4 |
| E02 | Dashboard und Projekt-Wizard | NOT_STARTED | E01 |
| E03 | Ticket-, Run- und Chatansichten | NOT_STARTED | E02 |
| E04 | UI-E2E und visuelle Prüfung | NOT_STARTED | E03 |
| S01 | Validator-Release und Publisher-Vertrag | NOT_STARTED | G5 und bestätigte F6-Architektur |
| S02 | ChatGPT Skill | NOT_STARTED | S01 |
| S03 | Beide Skill-Publish-Wege nachweisen | NOT_STARTED | S02 |
| H01 | Windows-Packaging, Backup und Restore | NOT_STARTED | G6 |
| H02 | Vollständige Windows-Testmatrix | NOT_STARTED | H01 |
| H03 | Betriebsdoku und Pilotplan | NOT_STARTED | H02 |
| R01 | Kontrollierter Pilot | NOT_STARTED | G7 und ausdrückliche Pilotfreigabe |
| R02 | Rollout je Projekt | NOT_STARTED | R01 akzeptiert und Userfreigabe je Projekt |

## Phasen-Gates

| Gate | Erforderliche Nachweise | Freigabepunkt |
| --- | --- | --- |
| G0 | P00-Abnahme, F1a/F1b und F2 PASS, v0.5-Foundation-Verträge freigegeben | Foundation |
| G1 | A01–A06 ACCEPTED und F3 PASS | Provider |
| G2 | B01–B04 ACCEPTED, F2 und F2b PASS | Workflow und Git |
| G3 | W01–W04 ACCEPTED, F4/F5/F7 PASS, F6-Designentscheidung vor betroffenen Integrationen | Board-Adapter |
| G4 | D01–D05 ACCEPTED | UI |
| G5 | E01–E04 ACCEPTED, bestätigte F6-Architektur und -Fähigkeit | Skill |
| G6 | S01–S03 ACCEPTED und beide echten Direct-Publish-Belege | Stabilisierung |
| G7 | H01–H03 ACCEPTED, T01–T62 in allen anwendbaren Schichten, echte Windows- und Sandbox-/Provider-Nachweise, Userfreigabe | Pilot |
| G8 | R01-Pilot akzeptiert und R02 je Projekt freigegeben | Projektbetrieb |

Vor Aktivierung von Auto-Push bleibt der kontrollierte Smoke am tatsächlichen Ziel-Remote separat zu belegen. Externe Boards, reale Provider und der ChatGPT-Workspace bleiben an die jeweiligen ausdrücklichen Freigaben gebunden.

## Offene Punkte und P00-Abnahmekriterien

| Kriterium | Status zur Prüfung |
| --- | --- |
| Separates Repository am gewünschten Pfad | Lokal verifiziert |
| v0.5-Dokumente, Schemata und Prüfscripte unverändert vorhanden | Lokal verifiziert |
| Spezifikation, lokale Links und 62 Pflichtfalldefinitionen vollständig | Lokal verifiziert |
| Alle vorhandenen Spezifikationsproben | 138/138 PASS |
| Statusprotokoll und geprüfte Ignore-Regeln | Vorbereitet |
| Getrennte temporäre Spike-Verzeichnisse | Leer angelegt und ignoriert |
| Keine Änderungen in V1 oder Produktivrepos | Erfüllt. Änderungen beschränkten sich auf den lokalen V2-Arbeitsbaum. |
| Git-Ausgangsstand und Reviewumfang dokumentiert | Erfüllt. Arbeitsbaum ungetrackt, Index leer, HEAD fehlt. |
| Baseline-Commit und unabhängige P00-Abnahme | Offen bis Review und ausdrücklicher Freigabe |

Der bisherige Blocker `ModuleNotFoundError: No module named 'jsonschema'` ist für die Spezifikationsumgebung behoben. Für F1a bleiben die dokumentierte P00-Abnahme, der Baseline-Commit und die Freigabe erforderlich. Windows-Feasibility, Live-Nachweise und Phasen-Gates sind ausstehend. C01 bleibt ausdrücklich akzeptiert.
