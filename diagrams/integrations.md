<!-- GENERATED FILE: do not edit. Source: model/. Regenerate with `python3 tools/generate_diagrams.py`. -->

# Integration map

Integration flows between the tools in the target state. An arrow points from
the master to the consumer; its label is the wave that introduces the flow.
Dashed arrows are flows named in the wave plan that have no file in
`model/integrations/` yet.

```mermaid
flowchart LR
  n_leanix(["SAP LeanIX"]):::n_leanix
  n_servicenow(["ServiceNow"]):::n_servicenow
  n_servicenow_cmdb(["ServiceNow CMDB"]):::n_servicenow_cmdb
  n_archer(["RSA Archer"]):::n_archer
  n_adonis(["BOC Adonis"]):::n_adonis
  n_clarity(["Clarity PPM"]):::n_clarity
  n_adonis -. "W3" .-> n_archer
  n_adonis -. "W2" .-> n_leanix
  n_adonis -. "W2" .-> n_servicenow_cmdb
  n_archer -. "W3" .-> n_adonis
  n_archer -. "W3" .-> n_leanix
  n_archer -. "W5" .-> n_servicenow
  n_clarity -. "W4" .-> n_archer
  n_clarity -. "W4" .-> n_leanix
  n_leanix -. "W2" .-> n_adonis
  n_leanix -. "W3" .-> n_archer
  n_leanix -. "W4" .-> n_clarity
  n_leanix -. "W1" .-> n_servicenow_cmdb
  n_servicenow -. "W2" .-> n_adonis
  n_servicenow -. "W3" .-> n_archer
  n_servicenow -. "W0" .-> n_leanix
  n_servicenow_cmdb -. "W3" .-> n_archer
  n_servicenow_cmdb -. "W1" .-> n_leanix
  classDef n_leanix fill:#dbeafe,stroke:#1d4ed8,color:#111827
  classDef n_leanix_planned fill:#dbeafe,stroke:#1d4ed8,color:#111827,stroke-dasharray:5 4
  classDef n_servicenow fill:#dcfce7,stroke:#15803d,color:#111827
  classDef n_servicenow_planned fill:#dcfce7,stroke:#15803d,color:#111827,stroke-dasharray:5 4
  classDef n_servicenow_cmdb fill:#ccfbf1,stroke:#0f766e,color:#111827
  classDef n_servicenow_cmdb_planned fill:#ccfbf1,stroke:#0f766e,color:#111827,stroke-dasharray:5 4
  classDef n_archer fill:#fee2e2,stroke:#b91c1c,color:#111827
  classDef n_archer_planned fill:#fee2e2,stroke:#b91c1c,color:#111827,stroke-dasharray:5 4
  classDef n_adonis fill:#fef3c7,stroke:#b45309,color:#111827
  classDef n_adonis_planned fill:#fef3c7,stroke:#b45309,color:#111827,stroke-dasharray:5 4
  classDef n_clarity fill:#ede9fe,stroke:#6d28d9,color:#111827
  classDef n_clarity_planned fill:#ede9fe,stroke:#6d28d9,color:#111827,stroke-dasharray:5 4
```

## Flows

| Flow | From | To | Wave | File |
|---|---|---|---|---|
| `servicenow-to-leanix-reference-data` | ServiceNow | SAP LeanIX | W0 | planned |
| `leanix-to-servicenow-cmdb-applications` | SAP LeanIX | ServiceNow CMDB | W1 | planned |
| `servicenow-cmdb-to-leanix-technology` | ServiceNow CMDB | SAP LeanIX | W1 | planned |
| `adonis-to-leanix-processes` | BOC Adonis | SAP LeanIX | W2 | planned |
| `adonis-to-servicenow-cmdb-processes` | BOC Adonis | ServiceNow CMDB | W2 | planned |
| `leanix-to-adonis-applications` | SAP LeanIX | BOC Adonis | W2 | planned |
| `servicenow-to-adonis-organization` | ServiceNow | BOC Adonis | W2 | planned |
| `adonis-to-archer-processes` | BOC Adonis | RSA Archer | W3 | planned |
| `archer-to-adonis-grc` | RSA Archer | BOC Adonis | W3 | planned |
| `archer-to-leanix-criticality` | RSA Archer | SAP LeanIX | W3 | planned |
| `leanix-to-archer-architecture` | SAP LeanIX | RSA Archer | W3 | planned |
| `servicenow-cmdb-to-archer-services` | ServiceNow CMDB | RSA Archer | W3 | planned |
| `servicenow-to-archer-operations` | ServiceNow | RSA Archer | W3 | planned |
| `clarity-to-archer-initiatives` | Clarity PPM | RSA Archer | W4 | planned |
| `clarity-to-leanix-initiatives` | Clarity PPM | SAP LeanIX | W4 | planned |
| `leanix-to-clarity-architecture` | SAP LeanIX | Clarity PPM | W4 | planned |
| `archer-to-servicenow-findings` | RSA Archer | ServiceNow | W5 | planned |
