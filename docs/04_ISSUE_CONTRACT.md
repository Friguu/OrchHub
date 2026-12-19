# Issue-Vertrag (Entwurf schema_version 2)
Eindeutiger Titel aus dem Board, genau ein Markdown-Fence mit Sprache orchestrator-json. Nur der JSON-Block ist fachlich und technisch bindend; sonstiger Markdown-Freitext dient Menschen als Anzeige (separater maschinenlesbarer Publisher-Release-Marker ist ausschließlich technische Herkunftsevidenz, keine Feature-Anforderung). Der Skill muss alle vereinbarten Anforderungen im Block erfassen, nicht nur in Fließtext. Titel muss nichtleer sein. GitHub und Jira werden in identische interne Struktur normalisiert. UI zeigt Syntaxfehler, Schema-JSON-Pointer und semantische Fehler.

JSON strikt: UTF-8, max 120.000 Zeichen pro Block als interne Obergrenze; tatsächliches Gesamtpayload-Limit je Connector zusätzlich strikt prüfen, doppelte Keys, NaN/Infinity, unbekannte Felder, falsche Typen und mehr als ein Block ablehnen. Fence-Parser keine zufällige Codeblock-Erkennung in verschachtelten Beispielen. Strukturierte Rich-Text-Konvertierung für Jira explizit testen. Schema Draft 2020-12; keine Remote-Refs. String-MinLength plus zusätzliche trim-Validierung; context_files nur echte sichere relative Pfade (kein '..', absolute/UNC/drive/ADS, keine Escape-Links). Semantische Validierung prüft Projekt, referenzierte Tickets, Zyklen, Rollen-Capabilities, Override-Allowlist, Retry-Numerik, freigegebene Check-Profile. Keine automatische Korrektur.

## V2-Felder
- schema_version: 2.
- feature: name, description, nichtleere acceptance_criteria, quality_requirements (explizit, darf leer sein), out_of_scope (explizit, darf leer sein), optionale context_files. Name ist Anzeige, niemals Identität.
- priority: P0–P4, default P2 in Projektprofil. P0 höchste Priorität.
- depends_on_issues: lokale lesbare Ticket-Keys/Nummern als Strings; Connector löst zu stabilen IDs auf; gleiche Projekt-/Repo-Zuordnung.
- bug_of: optionaler Ticket-Key; separate Link-Beziehung, nicht dependency. Auf stable issue ID im selben Projekt/Repo auflösen; Self-Link/Abnahmezyklus nach folgender Regel verboten.
- implement/review/fix: optional Rollen-Override (siehe Schema); prompt nur zusätzliche Rollenanforderungen, kein System-Prompt; null model bedeutet CLI-Standardmodell, kein stilles Überschreiben.
- review_loop.max_rounds: optionaler Override, Mindestwert 1.
- verification.profiles: zusätzliche lokal vordefinierte Profil-IDs; obligatorische Projektprofile niemals entfernbare Liste. Leere Liste = keine zusätzlichen, keine Abschaltung. Projekt muss mindestens ein lokal freigegebenes Pflichtprofil mit mindestens einem tatsächlich anwendbaren Check (nicht bloß Setup) besitzen. Alle effektiven obligatorischen Checks nicht überspringbar; Details 12.
- Projektkonfiguration enthält Repo, Branch, Provider und Rollen-Defaults, Security/Worktree, Checks inkl. Setup vs Check, Retry-Caps, Push, Brain, Board. Effektive Konfiguration global -> Projekt -> erlaubte Ticket-Overrides; object merge feldweise, Arrays ersetzen (Verification setzt explizit additive Semantik um); null und false sind bedeutungstragend; nicht erlaubter Override Fehler, keine stille Entfernung. JSON-Schema default ist Dokumentation, die Engine materialisiert und zeigt Herkunft separat.

## V1 vollständige Top-Level-Feldzuordnung
| V1 | V2 |
|---|---|
| id | Provider/Instance/stable issue ID und Run-ID, verwaltet |
| repository | Project-Zuordnung, kein Ticket-Pfad/Alias |
| agent | Fester Workflow mit implement/review/fix |
| provider | Rollenprofil und erlaubter Rollenoverride |
| provider_fallback | Rollenprofil/Override; [] schaltet Fallback explizit aus |
| model | Rollenprofil/Override, null CLI-Default |
| depends_on | depends_on_issues |
| feature | feature, ergänzt description; gleiche Akzeptanz-/Qualitäts-/Out-of-scope/context-Felder |
| prompt | feature.description + optionale Rollen-prompt-Ergänzungen + feste Systemtemplates |
| max_attempts | Rollenoverride, technisches Budget |
| retry_delay_seconds | Rollenoverride |
| max_retry_delay_seconds | Rollenoverride; semantisch >= retry_delay |
| limit_wait_seconds | Rollenoverride, poll; getrennte globale/Projekt Limit-Policy |
| limit_reset_buffer_seconds | Rollenoverride |
| timeout_seconds | Rollenoverride |
| auto_commit | verwaltet, ausschließlich sichere Promotion nach Gate |
| session_reuse | Rollenoverride default false; Resume identitätsgebunden |
| review_worktree | immer isoliert, kein Ticket-Override/share_paths |
| verification | lokal approbierte Profile statt Shell aus Issue |
| review_loop | max_rounds; fix_prompt/model/provider/fallback/timeout -> fix.*; fix_auto_commit verwaltet |
| review_sweep_for | kein automatisches Queue-Sweep in kontinuierlichem MVP; optional separat auditieren, niemals Human Review ersetzen |

V1 provider_fallback strings oder objects -> in V2 ausschließlich explizite Objekte, model optional. V2 neues reasoning_effort Feld als String, semantisch gegen Provider-Capability prüfen (keine stillen Mappings). Schema-Version bewusst inkompatibel; keine stille V1-Konvertierung. Ein späterer expliziter Migrator darf Draft-Issues erzeugen, aber keine bestehenden Projekte/Runs übernehmen, und keine automatische Ready-Freigabe.

## Normative Resolver-Regeln v0.4 (M01)
| Eingabe | Effektive Konfiguration |
|---|---|
| Feld fehlt | global -> Projekt -> erlaubter Rollenoverride; Herkunft persistieren |
| explizit null model | CLI-Default, beobachtetes Modell falls bekannt speichern, unbekannt nicht erfinden |
| false, [] | exakt übernehmen, [] deaktiviert Fallback; Verify profiles [] nur keine Extras |
| expliziter Providerwechsel | providergebundene model/effort nicht vom anderen Provider übernehmen; Zielprovider-Profil verwenden; fehlt dieses, model=null und effort=CLI default; explizite Werte gegen dessen Capability prüfen |
| Fallback ohne model | Zielprovider-Profil oder CLI-Default null; nie das Primärmodell mitnehmen |
| Wert über Projektcap / inkompatible Capability | konkreter Validierungsfehler, kein Clamping |
| CLI-Default/Version/Account verändert | keine stille Resume; bestehender Snapshot bleibt, frische Invocation nur nach nachgewiesener Kompatibilität, sonst Recovery/neuer expliziter Run |

Zahlen sprachübergreifend: JSON-Integer-Felder verlangen lexikalisch Integer (keine 1.0/1e0/Bool), inklusive schema_version; semantischer Parser vor Schema. Dezimaltokens vor jeder Binär-Float-Konvertierung exakt als Dezimalzahl (beliebige Präzision, maximal 128 Zeichen je Zahlentoken, maximal vier Exponentziffern (Betrag ≤9999)) parsen und gegen sämtliche globalen/Projekt-Caps vergleichen. Keine Rundung oder Clamping, weder im Skill noch im Backend. Sekundentimer ausschließlich exakt darstellbare ganzzahlige Millisekunden: 0,001 bis 86400 Sekunden inklusiv; abweichende feldbezogene Mindestwerte zusätzlich beachten. Bsp. 86400.00000000000000001 und 0.0001 ablehnen, 86399.999 und 86400 akzeptieren. Overflow, underflow, nicht-endliche Werte und unzulässige Exponenten ablehnen. Nach exakter Prüfung Timer als Integer-Millisekunden speichern; sichere Integer bis 2^53-1; Rollen attempts/rounds max 100. JSON Schema allein genügt nicht; dieselbe normierte Regel gilt für Projektkonfiguration und Skill. Alle Strings trim-nichtleer soweit Pflicht/ID, keine stille Mutation; UTF-8/CRLF deterministisch. Lexikalische Regeln außerhalb JSON Schema explizit prüfen; Pfade und Referenzen per Resolver. Schema/Prompt-Digests und alte Snapshots bei Updates interpretierbar halten.
 
## Transport-Vertrag
GitHub: genau ein eigener Top-Level Markdown code fence orchestrator-json, keine verschachtelte Beispielauswertung. Jira Cloud: genau ein top-level ADF codeBlock (language orchestrator-json, falls Roundtrip stabil) mit unmittelbar vorangestelltem exaktem Marker-Paragraph ORCHESTRATOR-JSON-V2; Marker plus Codeblock-Struktur bindend, language allein kein Identifikator. Keine Inline-/nested Matches, keine automatische Rekonstruktion beschädigter JSON-Inhalte. ADF text nodes in Reihenfolge lesen, CRLF normalisieren, Unicode unverändert. Editor-Roundtrip und maximale **gesamte** Payload-Größe (inkl. restlichem Text, Byte-/Zeichenlimit nach Vendor) in Phase 0.5 belegen. Falls Markervertrag nicht stabil, Spezifikation vor Connector-Implementierung ändern; keine Kürzung. 

## Separater Bug-Abnahmegraph (V03-03)
Gerichtete Kante Bug -> Original aus aufgelösten stabilen Issue-IDs im selben Projekt/Repo, nicht aus Feature-Namen. Maximal ein gültiger aktiver Original-Link pro Bug. Self-Link oder gerichteter Zyklus im Vorschlagsgraph mit allen bislang gültigen aktiven Kanten (auch offene/nicht integrierte Bug-Tickets) ablehnen. Bei vorgeschlagener Umhängung die Ersetzung nur simulieren; erst autorisierte Board-Korrektur plus vollständige validierte Beobachtung darf alte Kante wirksam beenden und neue aktivieren. Historische Ledger-Einträge niemals löschen. Konflikt-/ungültig editiertes Link-Evidence bleibt sichtbar; bisherigen gültigen Graph beibehalten, betroffene Originale und deren Abnahmevorfahren (Transitivpfad) fail-closed, kein Auto-Done. Unbekannte Referenz/partieller Graph -> keine Freigabe bis vollständige Auflösung. Kurze DB-Transaktion auf project bug_graph_version: komplette validierte Sicht + Zyklusprüfung + Version-CAS + Link-/Konflikt-Events, kein gleichzeitiges Einfügen gegenseitiger Bug-Kanten. Ungültiges Ready-Ticket ohne Run wird episode_blocked; nach technischer Integration nur Abnahme-/Revisionskonflikt, nie historische Runs ändern. Azyklische Bug-Ketten bleiben möglich; reine Abnahmegraphkanten blockieren keine sonst gültige technische Dependency.

## Gemeinsamer Validator-Release (V03-07)
schema_version=2 des Issue-Payloads unverändert; **validator_release_id + validator_release_digest** unabhängig davon bindend. Ein Release-Manifest listet ID, Schema-Version und SHA-256 der exakten Schema-Dateien, versionierte Parser-/Semantikregeln (inkl. Zahlentokens, Millisekunden, Duplikate, Fence/ADF-Normalisierung, Trim, Result-Regeln, Graph-/Resolver-Regeln), Hashes der normativen Regelartefakte und gemeinsamen Konformitätsvektoren, Hash/Version der tatsächlich benutzten Validator-Artefakte je Plattform. Digest = SHA-256 der eindeutigen UTF-8-Manifestbytes (deterministisch serialisiert, ohne eigenes Digest-Feld); Manifest unveränderlich, jede Änderung der Regeln, Vektoren oder Artefakte erzeugt neuen Release. Kein Produktionsmanifest behauptet, solange nur Spezifikation vorliegt.
Engine und Skill/Publisher prüfen Release-ID/Digest gegen konfigurierte freigegebene identische Release-Identität, alle gemeinsamen Artefakte/Regeln und Vektoren; unterschiedliche Plattformartefakte müssen beide ausdrücklich in demselben Manifest autorisiert und konform sein. Gemeinsamer lokaler statischer Teil + kontextabhängiger Engine-Resolver: Skill darf weiterhin keine Repo-/Doku-/Brain-/bestehenden Issue-Inhalte lesen; referenz- und graphabhängige Checks im Orchestrator bleiben verbindlich und als dort ausstehend sichtbar. Keine vorgetäuschte vollständige semantische Boardprüfung im Skill. Publisher validiert erneut serverseitig denselben Release, Payload und Ziel-Konfigurationsrevision vor Open/Create und jedem Ready-Write; Versionsabweichung -> kein weiterer Write, neue Vorschau und User-Freigabe erforderlich. Bereits angelegte Open-Issues bleiben sichtbar.
Engine persistiert tatsächlich angewandten Release an Validierung, Config, Revision, Run, Invocation/Gate (inkl. Result-Validator) und Publication Receipt. Publisher schreibt maschinenlesbaren Release-Marker mit ID/Digest, Payload-Hash und Operation-ID in erlaubte Issue-Metadaten/Markdown außerhalb JSON (kein neues JSON-Feld, kein Trust in Marker allein); F6 Roundtrip prüfen. Engine validiert jedes Ticket selbst, bekannte abweichende Publisher-Marker -> Blocked bis bestätigte neue Validierung/Freigabe; manuell geschriebene Tickets ohne Marker nach aktueller freigegebener Engine-Version validieren. Payload-Hash über eindeutig längenpräfixierte UTF-8-Felder Board-Titel und exakte normalisierte JSON-Blockbytes (CRLF -> LF), ohne Marker und Freitext, im Preview/Receipt identisch berechnen; Target und Status sind separat gebunden. Marker ohne passende Payload-Evidenz ist kein Freigabebeweis. Updates: laufende Snapshots mit ihrem Release reproduzierbar halten, nicht still auf neues Regelwerk umstellen; fehlt alter Validator -> Recovery. Vektoren für Engine und Publisher identisch prüfen (gültig/ungültig, Fehlercode); alte Validatorversion mit identischem Schema muss vor Publish abgewiesen werden.

V0.5: Claim-Budget (Versuche und Timeout) ausschließlich Projektkonfiguration, keine neuen JSON-Felder. Abhängige Skill-Drafts sind noch keine publizierbaren Issues; echte Vorgänger-Keys erst nach Receipt in neue exakte Vorschau übernehmen (07). Schema-Version und Validatorvertrag unverändert; Payload-Hashes nicht still aktualisieren.
