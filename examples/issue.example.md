# Inventar sortieren

```orchestrator-json
{
  "schema_version": 2,
  "feature": {
    "name": "Inventar sortieren",
    "description": "Das Inventar kann nach Name und Seltenheit sortiert werden.",
    "acceptance_criteria": [
      "Name und Seltenheit sind auswählbar.",
      "Sortierung bleibt nach Neuladen erhalten."
    ],
    "quality_requirements": [
      "Regressionstests für die Wiederherstellung ergänzen."
    ],
    "out_of_scope": [
      "Inventarfilter"
    ]
  },
  "priority": "P2",
  "depends_on_issues": [],
  "implement": {
    "provider": "codex",
    "model": null
  },
  "review": {
    "provider": "claude"
  },
  "review_loop": {
    "max_rounds": 3
  },
  "verification": {
    "profiles": []
  }
}
```
