# Anforderungen
MUST = verbindlich, SHOULD = empfohlen, MAY = später optional. Technische Defaults in diesem Paket sind Vorschläge zur Freigabe.

## Fachlich verbindlich
| ID | Anforderung / überprüfbares Ergebnis |
|---|---|
| R01 | Lokaler manuell gestarteter Windows-Hintergrunddienst, Browser-UI. Browser schließen beendet keinen Agenten; Dienststop hat definierte Recovery. |
| R02 | Wizard für GitHub Projects oder Jira, Board/Projekt und genau ein lokales Repository, Zielbranch und individuelle Statuszuordnung. Verschiedene Projekte können verschiedene Connectoren nutzen. |
| R03 | Auf Ready gesetzte neue Tickets werden automatisch erkannt; Open löst niemals Ausführung aus. Bereits Ready beim Dienststart werden berücksichtigt. |
| R04 | Ein festes versioniertes Issue-Schema auf Markdown+JSON, identisch für beide Boards. Strikte statische Validierung; unbekannte Felder und doppelte JSON-Schlüssel führen zu Fehler. |
| R05 | Keine KI in der Anwendung; keine KI-Klassifikation, Zerlegung, Priorisierung oder Agentenauswahl. Agenten werden nur explizit für Implementierung, Review, Fix gestartet. |
| R06 | Codex und Claude; Rollenprofile je Projekt, erlaubte Ticket-Overrides, optionaler Fallback. |
| R07 | Maximal ein aktiver Ticketlauf pro tatsächlichem Repository (auch wenn mehrere Pfade/Boards darauf weisen); unabhängige Repos dürfen parallel laufen. |
| R08 | Priorität dann FIFO, keine implizite KI-Priorisierung; Abhängigkeit erst nach gültigem Agent-PASS und Commit erfüllt. |
| R09 | Isolierte Arbeitsstände, Review-/Fix-Loop und unabhängige Verification. CLI-Rechte unverändert; keine OS-Sandbox durch App. |
| R10 | Genau ein geprüfter direkter Base-Nachfolger (auch leerer Nachweis-Commit) im verwalteten, nicht ausgecheckten Zielbranch; separater User-Checkout. Push pro Projekt wählbar. Kein PR. |
| R11 | Board-Phasen Open, Ready, Implementation, Agent Review, Human Review, Done, Blocked. Kein automatisches Done. |
| R12 | Nach Human Review sofort nächstes ausführbares Ticket. Mensch prüft/akzeptiert ausschließlich auf Board; negatives Human Review: neues verknüpftes Bug-Ticket, Original bleibt Human Review bis Fehler behoben und Mensch erneut akzeptiert. |
| R13 | Unabhängige Tickets laufen nach terminaler Blockierung weiter, sofern Repo sicher. Abhängige warten. |
| R14 | Read-only Chats pro Agentenaufruf, lokal und ticketbezogen: genaue übergebene Eingaben, tatsächliche Provider-Ausgaben, strukturierte Ergebnisse und Metadaten; kein Nachrichten-Eingabefeld. |
| R15 | Project Brain pro Projekt; Coding-Agenten dürfen Änderungen vorschlagen/umsetzen, nur nach Review veröffentlichen. |
| R16 | ChatGPT-Skill (nur ChatGPT): Feature-Diskussion, Schema, Vorschau, User wählt Open/Ready, Veröffentlichung auf Zielboard. Kein eigenständiger Zugriff auf Projektdoku, Brain, Repo oder bestehende Issues; Kontext ausschließlich Userangaben. |
| R17 | Persistente States, Audit, technisch sichere Wiederaufnahme, Doctor, optionale Errors-only-Ansicht und CLI. |
| R18 | Neues Repository. Keine automatische Migration/V1-Runtime-Änderung; bestehende Projekte bleiben unangetastet. |

## Nichtfunktional
- Fail closed: fehlende/inkonsistente Evidenz kein PASS, keine stillen Defaults, keine unkontrollierten Zustandsänderungen.
- Jede Regel anhand versionierter Konfiguration, Snapshot und Audit-Ereignissen nachvollziehbar.
- Keine mutierende Claim-Aktion ohne validierten Snapshot und Reservierung; explizite Blocked-Diagnose bei ungültigem Issue nur mit frischem Statusguard. Kein Agentenstart bei unbekanntem Status.
- Board-Secrets in OS-geschütztem Speicher; selbst lokale API ist nicht öffentlich und gegen fremde Browser-Origins geschützt. Keine Secrets absichtlich in Issue/Prompt/Logs.
- Windows-Pfade, Unicode, Prozessbaum, Sleep/Wake, File-Locks, hängende CLIs, Git-Worktree-Cleanup testen. Limits und Wartezeiten persistent.
- Standardkonfiguration: 1 aktives Ticket je Repo; global 2 gleichzeitig laufende Agenten (änderbar); 30 s Polling, Backoff; 3 fachliche Review-Runden, 3 technische Versuche; keine automatische Anmeldung/Installation oder Provider-Käufe; kein Fallback default; auto-push aus; Änderungen dieser Vorschläge sichtbar.
- C01 ausdrücklich akzeptiert: keine zusätzliche Sandbox, kein separater Account, keine Betriebssystemrechte-Verwaltung. Agenten/Verification unter vorhandener lokaler Identität und unveränderten CLI-Sicherheitsregeln. Worktrees keine Sicherheitsgrenze. Nicht als technisch behoben darstellen.
- V2 muss offline mit Mock-Boards und Fake-Providern end-to-end ausführbar sein.

## Nicht im MVP
Keine öffentliche Web-App, keine Cloud-Worker, keine direkte Chat-Funktion, keine KI-Planung im Runner, kein Multi-Repo-Ticket, keine frei programmierbaren Workflows/Shell-Befehle aus Issues, keine autonome Human-Abnahme, kein PR-Workflow, kein automatisch generiertes Sammelreview. Ein optionaler späterer Regression-/Audit-Run ist separat, nicht Ersatz für Ticket-Gates.

## Normative Ergänzungen v0.2
Ein führendes Board und eine Projektkonfiguration je Repository; keine Spiegelung. Jira Cloud. Bei dauerhaftem Push-/Sync-Fehler Projekt pausieren. Autorisierte menschliche Done-Evidenz, Bug-Link als Ablehnung, kein zusätzliches Ablehnungsfeld. Übergänge/Outcomes nach 03/13, Agentenschemas nach 12. Externe Fähigkeiten vor abhängiger Implementierungsphase nachweisen (14).

## Konkretisierung v0.3
Normative Guards in 03/05/12/13: Fetch darf keinen Zielref verändern, Base-Adoption ist eine separate autorisierte Operator-Aktion; Prozess-Lebensdauer schließt alle Setup-/Check-Prozesse ein. Technische Run-Historie und menschliche Abnahmeepisode sind getrennt. Backup umfasst Git-Objekte, auch ohne Push. Full Product GO erfordert Skill Direct-Publish beider Boards. C01 bleibt unverändert akzeptiert.

## Konkretisierung v0.4
Zwingend mindestens ein tatsächlich anwendbarer unabhängiger Pflichtcheck pro aktivem Projekt/Claim. Push nur bei nachweislich atomarem bestehendem Remote-Ref-Guard und Fast-forward. Separater azyklischer Abnahmegraph; Marker vor sichtbarem Human Review. Gemeinsamer versionierter Validatorvertrag. C01 und bisherige fachliche Entscheidungen bleiben unverändert.

## Konkretisierung v0.5
Kanonischer Issue-Guard auch über Board-Wechsel; eindeutiges endliches Claim-Budget; Agent-Review-Korrekturpfad nur bei unbewiesener initialer Publikation; gestufte Skill-Freigaben bei abhängigen Tickets. Fachliche Grundentscheidungen unverändert, C01 akzeptiert.
