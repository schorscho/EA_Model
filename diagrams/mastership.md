<!-- GENERATED FILE: do not edit. Source: model/. Regenerate with `python3 tools/generate_diagrams.py`. -->

# Mastership map

Which tool masters each object type (the single source of truth for it).
Dashed boxes are planned objects from [matrix.md](../model/mastership/matrix.md).
Attribute exceptions (E1 to E3) are in the matrix, not in this picture.

```mermaid
flowchart TB
  subgraph n_clarity_box["Clarity PPM masters"]
    direction LR
    n_demand["Demand (planned)"]:::n_clarity_planned
    n_initiative["Initiative"]:::n_clarity
    n_portfolio["Portfolio (planned)"]:::n_clarity_planned
    n_strategic_objective["Strategic objective (planned)"]:::n_clarity_planned
  end
  style n_clarity_box fill:none,stroke:#6d28d9
  subgraph n_adonis_box["BOC Adonis masters"]
    direction LR
    n_business_process["Business process"]:::n_adonis
    n_process_role["Process role (planned)"]:::n_adonis_planned
  end
  style n_adonis_box fill:none,stroke:#b45309
  subgraph n_archer_box["RSA Archer masters"]
    direction LR
    n_business_impact_assessment["Business impact assessment (planned)"]:::n_archer_planned
    n_control["Control"]:::n_archer
    n_finding["Finding (planned)"]:::n_archer_planned
    n_policy["Policy (planned)"]:::n_archer_planned
    n_risk["Risk"]:::n_archer
    n_third_party_engagement["Third party engagement (planned)"]:::n_archer_planned
  end
  style n_archer_box fill:none,stroke:#b91c1c
  subgraph n_servicenow_cmdb_box["ServiceNow CMDB masters"]
    direction LR
    n_application_service["Application service"]:::n_servicenow_cmdb
    n_infrastructure_ci["Infrastructure ci (planned)"]:::n_servicenow_cmdb_planned
    n_technology_product["Technology product"]:::n_servicenow_cmdb
  end
  style n_servicenow_cmdb_box fill:none,stroke:#0f766e
  subgraph n_servicenow_box["ServiceNow masters"]
    direction LR
    n_business_service["Business service (planned)"]:::n_servicenow_planned
    n_incident["Incident (planned)"]:::n_servicenow_planned
    n_location["Location (planned)"]:::n_servicenow_planned
    n_organizational_unit["Organisational unit"]:::n_servicenow
    n_person["Person"]:::n_servicenow
    n_support_group["Support group (planned)"]:::n_servicenow_planned
    n_technology_service["Technology service (planned)"]:::n_servicenow_planned
    n_vendor["Vendor"]:::n_servicenow
  end
  style n_servicenow_box fill:none,stroke:#15803d
  subgraph n_leanix_box["SAP LeanIX masters"]
    direction LR
    n_application["Application"]:::n_leanix
    n_business_capability["Business capability"]:::n_leanix
    n_data_object["Data object (planned)"]:::n_leanix_planned
    n_interface["Interface (planned)"]:::n_leanix_planned
    n_technology_category["Technology category (planned)"]:::n_leanix_planned
  end
  style n_leanix_box fill:none,stroke:#1d4ed8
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

## Matrix

**M** = master, C = consumer.

| Object | SAP LeanIX | ServiceNow | ServiceNow CMDB | RSA Archer | BOC Adonis | Clarity PPM |
|---|---|---|---|---|---|---|
| Application | **M** |  | C | C | C | C |
| Application service | C |  | **M** | C |  |  |
| Business capability | **M** |  | C | C | C | C |
| Business impact assessment (planned) |  |  |  | **M** |  |  |
| Business process | C |  | C | C | **M** |  |
| Business service (planned) | C | **M** |  | C |  |  |
| Control |  |  |  | **M** | C |  |
| Data object (planned) | **M** |  | C | C | C |  |
| Demand (planned) | C |  |  |  |  | **M** |
| Finding (planned) | C | C |  | **M** |  |  |
| Incident (planned) |  | **M** |  | C |  |  |
| Infrastructure ci (planned) |  |  | **M** | C |  |  |
| Initiative | C |  |  | C |  | **M** |
| Interface (planned) | **M** |  |  | C |  |  |
| Location (planned) | C | **M** |  | C |  |  |
| Organisational unit | C | **M** |  | C | C | C |
| Person | C | **M** |  | C | C | C |
| Policy (planned) |  |  |  | **M** | C |  |
| Portfolio (planned) | C |  |  |  |  | **M** |
| Process role (planned) |  |  |  | C | **M** |  |
| Risk | C |  |  | **M** | C |  |
| Strategic objective (planned) | C |  |  |  |  | **M** |
| Support group (planned) | C | **M** |  |  |  |  |
| Technology category (planned) | **M** |  | C |  |  |  |
| Technology product | C |  | **M** | C |  |  |
| Technology service (planned) |  | **M** |  | C |  |  |
| Third party engagement (planned) | C | C |  | **M** |  |  |
| Vendor | C | **M** |  | C |  | C |
