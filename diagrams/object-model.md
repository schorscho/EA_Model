<!-- GENERATED FILE: do not edit. Source: model/. Regenerate with `python3 tools/generate_diagrams.py`. -->

# Object model

Every object type in the target model and the relationship types between them.
Solid boxes and lines have a model file; dashed ones are listed in
[matrix.md](../model/mastership/matrix.md) but not modelled yet.

Colour = master tool: SAP LeanIX (#1d4ed8), ServiceNow (#15803d), ServiceNow CMDB (#0f766e), RSA Archer (#b91c1c), BOC Adonis (#b45309), Clarity PPM (#6d28d9).

```mermaid
flowchart LR
  n_application["Application"]:::n_leanix
  n_application_service["Application service"]:::n_servicenow_cmdb
  n_business_capability["Business capability"]:::n_leanix
  n_business_impact_assessment["Business impact assessment (planned)"]:::n_archer_planned
  n_business_process["Business process"]:::n_adonis
  n_business_service["Business service (planned)"]:::n_servicenow_planned
  n_control["Control"]:::n_archer
  n_data_object["Data object (planned)"]:::n_leanix_planned
  n_demand["Demand (planned)"]:::n_clarity_planned
  n_finding["Finding (planned)"]:::n_archer_planned
  n_incident["Incident (planned)"]:::n_servicenow_planned
  n_infrastructure_ci["Infrastructure ci (planned)"]:::n_servicenow_cmdb_planned
  n_initiative["Initiative"]:::n_clarity
  n_interface["Interface (planned)"]:::n_leanix_planned
  n_location["Location (planned)"]:::n_servicenow_planned
  n_organizational_unit["Organisational unit"]:::n_servicenow
  n_person["Person"]:::n_servicenow
  n_policy["Policy (planned)"]:::n_archer_planned
  n_portfolio["Portfolio (planned)"]:::n_clarity_planned
  n_process_role["Process role (planned)"]:::n_adonis_planned
  n_risk["Risk"]:::n_archer
  n_strategic_objective["Strategic objective (planned)"]:::n_clarity_planned
  n_support_group["Support group (planned)"]:::n_servicenow_planned
  n_technology_category["Technology category (planned)"]:::n_leanix_planned
  n_technology_product["Technology product"]:::n_servicenow_cmdb
  n_technology_service["Technology service (planned)"]:::n_servicenow_planned
  n_third_party_engagement["Third party engagement (planned)"]:::n_archer_planned
  n_vendor["Vendor"]:::n_servicenow
  n_application -- "consumes 1:n" --> n_application_service
  n_application -- "owned by n:m" --> n_organizational_unit
  n_application_service -. "depends on n:m" .-> n_infrastructure_ci
  n_application -- "supports n:m" --> n_business_capability
  n_application -. "uses n:m" .-> n_data_object
  n_application -- "uses n:m" --> n_technology_product
  n_business_service -. "delivered by n:m" .-> n_application_service
  n_infrastructure_ci -. "instance of n:1" .-> n_technology_product
  n_control -- "embedded in n:m" --> n_business_process
  n_control -- "mitigates n:m" --> n_risk
  n_third_party_engagement -. "covers n:m" .-> n_vendor
  n_third_party_engagement -. "covers n:m" .-> n_business_service
  n_third_party_engagement -. "covers n:m" .-> n_application
  n_finding -. "raised on object n:m" .-> n_control
  n_finding -. "raised on object n:m" .-> n_application
  n_finding -. "raised on object n:m" .-> n_business_process
  n_finding -. "raised on object n:m" .-> n_vendor
  n_incident -. "affects n:m" .-> n_business_service
  n_incident -. "affects n:m" .-> n_application_service
  n_initiative -- "affects n:m" --> n_application
  n_initiative -. "contributes to n:m" .-> n_strategic_objective
  n_initiative -. "in n:1" .-> n_portfolio
  n_interface -. "connects n:2" .-> n_application
  n_interface -. "transfers n:m" .-> n_data_object
  n_business_process -- "realizes n:m" --> n_business_capability
  n_business_process -- "uses n:m" --> n_application
  n_risk -- "affects object n:m" --> n_application
  n_risk -- "affects object n:m" --> n_business_process
  n_risk -- "affects object n:m" --> n_vendor
  n_risk -- "affects object n:m" --> n_application_service
  n_technology_product -- "from n:1" --> n_vendor
  n_technology_product -. "in n:1" .-> n_technology_category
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

## Relationships

| Relationship | From → to | Cardinality | Master | File |
|---|---|---|---|---|
| Application consumes application service | application → application-service | 1:n | servicenow-cmdb | [application-consumes-application-service](../model/relationships/application-consumes-application-service.md) |
| Application owned by organisational unit | application → organizational-unit | n:m (role: owner / user) | leanix | [application-owned-by-org-unit](../model/relationships/application-owned-by-org-unit.md) |
| application service depends on ci | application-service → infrastructure-ci | n:m | servicenow-cmdb | planned |
| Application supports capability | application → business-capability | n:m | leanix | [application-supports-capability](../model/relationships/application-supports-capability.md) |
| application uses data object | application → data-object | n:m | leanix | planned |
| Application uses technology product | application → technology-product | n:m | servicenow-cmdb | [application-uses-technology-product](../model/relationships/application-uses-technology-product.md) |
| business service delivered by application service | business-service → application-service | n:m | servicenow | planned |
| ci instance of technology product | infrastructure-ci → technology-product | n:1 | servicenow-cmdb | planned |
| Control embedded in process | control → business-process | n:m | adonis | [control-embedded-in-process](../model/relationships/control-embedded-in-process.md) |
| Control mitigates risk | control → risk | n:m | archer | [control-mitigates-risk](../model/relationships/control-mitigates-risk.md) |
| engagement covers vendor service | third-party-engagement → vendor / business-service / application | n:m | archer | planned |
| finding raised on object | finding → control / application / business-process / vendor | n:m | archer | planned |
| incident affects service | incident → business-service / application-service | n:m | servicenow | planned |
| Initiative affects application | initiative → application | n:m (impact: add / change / retire) | leanix | [initiative-affects-application](../model/relationships/initiative-affects-application.md) |
| initiative contributes to objective | initiative → strategic-objective | n:m | clarity | planned |
| initiative in portfolio | initiative → portfolio | n:1 | clarity | planned |
| interface connects applications | interface → application | n:2 | leanix | planned |
| interface transfers data object | interface → data-object | n:m | leanix | planned |
| Process realizes capability | business-process → business-capability | n:m | adonis | [process-realizes-capability](../model/relationships/process-realizes-capability.md) |
| Process uses application | business-process → application | n:m | adonis | [process-uses-application](../model/relationships/process-uses-application.md) |
| Risk affects object | risk → application / business-process / vendor / application-service | n:m | archer | [risk-affects-object](../model/relationships/risk-affects-object.md) |
| Technology product from vendor | technology-product → vendor | n:1 | servicenow-cmdb | [technology-product-from-vendor](../model/relationships/technology-product-from-vendor.md) |
| technology product in category | technology-product → technology-category | n:1 | leanix | planned |
