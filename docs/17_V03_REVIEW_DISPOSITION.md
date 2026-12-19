# Drittes Codex-Review – Disposition v0.4
Review zur v0.3 vom 19.12.2026: 0 CRITICAL, 4 HIGH, 3 MEDIUM, 1 LOW. Alle acht Findings auf Spezifikationsebene adressiert; keine Behauptung implementierter oder live verifizierter Fixes. Die übrigen acht Findings N01, N03, N04, N06, N09, N10, N11, N12 bleiben adressiert; N02/N05/N07/N08 wurden durch diese Revision präzisiert. C01 bleibt akzeptiert, keine zusätzlichen OS-Sicherheitsgrenzen.

| Finding | Maßnahme | Normativer Vertrag / Abnahme |
|---|---|---|
| V03-01 HIGH (N02) | Ein Dispatch-Handler, aktionsspezifische Owner und Versionsguards; Membership-Guard, Projektaktion mit exklusivem Repo-Lock, Diagnose/Abnahme/Publisher ohne künstlichen Run. Terminale Runs unveränderlich. | 05, 13; T51, T40 |
| V03-02 HIGH (N08) | Persistierte Deadline in derselben Dispatch-CAS-Transaktion nochmals prüfen, bei Ablauf revoked/blocked bzw. publish_blocked, bei unbekannter Aktion reconcile-only. Explizites begrenztes Publish-Recovery ohne neuen Agent. | 13; T52, T46 |
| V03-03 HIGH (N05) | Separater azyklischer Bug-Abnahmegraph auf stabilen IDs, Self-Links/Umhängezyklen ablehnen, graph-version CAS, alte gültige Link-Evidenz und Konflikte bewahren. Bug eines Bugs möglich. | 03/04/05; T53, T43, F7 |
| V03-04 HIGH (N07) | Bestehender Remote-Ref mit exakt erwartetem SHA atomar vergleichen, separat Fast-forward-Ancestry beweisen. Keine automatische Neuerstellung, kein Force-Overwrite. F2b reproduziert Lösch-/Update-Rennen; tatsächliche Zielremote-Capability vor Auto-Push. | 03/05/13/14; T54, T45, F2b |
| V03-05 MEDIUM (N05) | Release-Record mit reservierter Episode, Pflichtmarker vor Human Review, Readback/historische Transition-Evidenz; gepufferte Done-Events; technische Finalisierung vs menschlicher Konflikt getrennt. | 03/05/13/14; T55, T43, F7 |
| V03-06 MEDIUM | Mindestens ein tatsächlich anwendbarer unabhängiger Pflichtcheck pro aktivem Projekt und Claim; kein vacuous PASS; fehlende Evidence technical, keine Fachrunde. | 03/04/12/13; T56, T30 |
| V03-07 MEDIUM | Gemeinsames versioniertes Manifest für Schema, semantische Regeln, Validatorartefakte und Vektoren; Release an Preview, Publisher, Config/Run/Gate und Marker gebunden, Drift stoppt Publish. Kontextauflösung allein Engine. | 04/05/07/12; T57, T22/T44, F6 |
| V03-08 LOW | UTF-8 explizit in Vertragsprobe, Fremd-Encoding Linux-Probe; tatsächlicher Windows-Standardlauf bleibt T58-Abnahme. | checks/validate_contract_probes.py, T58 |

## Entscheidungen und Grenzen
- Projekt ohne unabhängiges wirksames Pflichtprüfprofil ist nicht aktivierbar (User hat Empfehlung angenommen).
- Technische Konkretisierung: Auto-Push nur mit belegter Existing-Ref-CAS-Fähigkeit plus Fast-forward-Nachweis. Konkrete Git-Transportmechanik bleibt F2b; gewöhnlicher non-force Push genügt nicht. Kein tatsächlicher Remote-Test in dieser Revision.
- Initialer Release-Record ist kein neuer aktiver Human-Review-Zustand; er trägt nur die reservierte Episode-ID und Publikationsnachweise. Done zwischen Board-Transition und lokaler Finalisierung kann nur bei vollständig nachgewiesener aktueller Episode gelten. Bei unklarer technischer Publikation Recovery, bei reinem Abnahmekonflikt technischer Run completed.
- Neue bounded operator recovery für bereits integrierte Publikation nach Deadline, nicht für neue Implementierung; verhindert unauflösbaren Deadline-Blocker. Kein neues KI- oder Sandbox-Modul.
- Schema-Payload bleibt Version 2, Result-Payload bleibt Version 1; Validator-Release ist eigenständige Vertragsidentität. Kein installierter oder produktiv gepinnter Validator behauptet.
- Phase 0.5 isoliert parallel möglich. Phase 1 erst nach Review und tatsächlichem F1/F2-Nachweis. F2b vor Phase 3, F7 vor Board-Abnahme, F6 vor betroffenem Integrationsdesign und vollständigem Skill-Release. Vor Phase 1 SQLite >=3.51.3 verifizieren (vorheriger Windows-Review: 3.50.4).


Historischer v0.4-Stand: viertes Review verifiziert 114 Prüfungen auf Windows, V03-01 und V03-05 teilweise adressiert; v0.5 präzisiert diese plus Claim-Retries und Skill-Batches. Siehe 18_V04_REVIEW_DISPOSITION.md.
