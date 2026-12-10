---
id: mastership-matrix
kind: matrix
design_ref:
  - "design.md#d4-object-types-and-mastership"
  - "design.md#d6-attribute-level-exceptions"
  - "design.md#d5-relationship-types-and-mastership"
  - "design.md#d12-grc-references-in-consumer-tools"
status: target
---

# Mastership matrix

`M` = master, `C` = consumer, `-` = not used. Each row has exactly one `M` (R3).
Columns are the tool ids from `docs/model-conventions.md`.

"Fed by" names, for every `C`, the integration flow from design D8 that carries the
object from its master (R4), with its wave, or an `external:` / `manual:` note.
All integration files are **planned (run 2)** (step S5). Object files marked
"planned (run 2)" are step S2; their links resolve once run 2 creates them. Relationship
files marked "planned (run 2)" are the rest of step S3 and are not linked yet.

## 1. Object types (28)

| Object (file) | leanix | servicenow | servicenow-cmdb | archer | adonis | clarity | Fed by (consumer ← flow, wave) |
|---|---|---|---|---|---|---|---|
| [strategic-objective](../objects/strategic-objective.md) planned (run 2) | C | - | - | - | - | M | leanix ← `clarity-to-leanix-initiatives` (W4) |
| [portfolio](../objects/portfolio.md) planned (run 2) | C | - | - | - | - | M | leanix ← `clarity-to-leanix-initiatives` (W4) |
| [demand](../objects/demand.md) planned (run 2) | C | - | - | - | - | M | leanix ← `clarity-to-leanix-initiatives` (W4) |
| [initiative](../objects/initiative.md) | C | - | - | C | - | M | leanix ← `clarity-to-leanix-initiatives` (W4); archer ← `clarity-to-archer-initiatives` (W4) |
| [business-capability](../objects/business-capability.md) | M | - | C | C | C | C | servicenow-cmdb ← `leanix-to-servicenow-cmdb-applications` (W1); adonis ← `leanix-to-adonis-applications` (W2); archer ← `leanix-to-archer-architecture` (W3); clarity ← `leanix-to-clarity-architecture` (W4) |
| [business-process](../objects/business-process.md) | C | - | C | C | M | - | leanix ← `adonis-to-leanix-processes` (W2); servicenow-cmdb ← `adonis-to-servicenow-cmdb-processes` (W2); archer ← `adonis-to-archer-processes` (W3) |
| [process-role](../objects/process-role.md) planned (run 2) | - | - | - | C | M | - | archer ← `adonis-to-archer-processes` (W3) |
| [organizational-unit](../objects/organizational-unit.md) | C | M | - | C | C | C | leanix ← `servicenow-to-leanix-reference-data` (W0); adonis ← `servicenow-to-adonis-organization` (W2); archer ← `servicenow-to-archer-operations` (W3); clarity: **external: HR** (A17, until Q1) |
| [person](../objects/person.md) | C | M | - | C | C | C | leanix ← `servicenow-to-leanix-reference-data` (W0); adonis ← `servicenow-to-adonis-organization` (W2); archer ← `servicenow-to-archer-operations` (W3); clarity: **external: HR/IAM** (A17, until Q1) |
| [support-group](../objects/support-group.md) planned (run 2) | C | M | - | - | - | - | leanix ← `servicenow-to-leanix-reference-data` (W0) |
| [vendor](../objects/vendor.md) | C | M | - | C | - | C | leanix ← `servicenow-to-leanix-reference-data` (W0); archer ← `servicenow-to-archer-operations` (W3); clarity: **external: ERP** (A7, until Q1) |
| [location](../objects/location.md) planned (run 2) | C | M | - | C | - | - | leanix ← `servicenow-to-leanix-reference-data` (W0); archer ← `servicenow-to-archer-operations` (W3) |
| [application](../objects/application.md) | M | - | C | C | C | C | servicenow-cmdb ← `leanix-to-servicenow-cmdb-applications` (W1); adonis ← `leanix-to-adonis-applications` (W2); archer ← `leanix-to-archer-architecture` (W3); clarity ← `leanix-to-clarity-architecture` (W4) |
| [interface](../objects/interface.md) planned (run 2) | M | - | - | C | - | - | archer ← `leanix-to-archer-architecture` (W3) |
| [data-object](../objects/data-object.md) planned (run 2) | M | - | C | C | C | - | servicenow-cmdb ← `leanix-to-servicenow-cmdb-applications` (W1); adonis ← `leanix-to-adonis-applications` (W2); archer ← `leanix-to-archer-architecture` (W3) |
| [technology-category](../objects/technology-category.md) planned (run 2) | M | - | C | - | - | - | servicenow-cmdb ← `leanix-to-servicenow-cmdb-applications` (W1) |
| [technology-product](../objects/technology-product.md) | C | - | M | C | - | - | leanix ← `servicenow-cmdb-to-leanix-technology` (W1); archer ← `servicenow-cmdb-to-archer-services` (W3) |
| [application-service](../objects/application-service.md) | C | - | M | C | - | - | leanix ← `servicenow-cmdb-to-leanix-technology` (W1); archer ← `servicenow-cmdb-to-archer-services` (W3) |
| [infrastructure-ci](../objects/infrastructure-ci.md) planned (run 2) | - | - | M | C | - | - | archer ← `servicenow-cmdb-to-archer-services` (W3) |
| [business-service](../objects/business-service.md) planned (run 2) | C | M | - | C | - | - | leanix ← `servicenow-to-leanix-reference-data` (W0); archer ← `servicenow-to-archer-operations` (W3) |
| [technology-service](../objects/technology-service.md) planned (run 2) | - | M | - | C | - | - | archer ← `servicenow-to-archer-operations` (W3) |
| [incident](../objects/incident.md) planned (run 2) | - | M | - | C | - | - | archer ← `servicenow-to-archer-operations` (W3) |
| [risk](../objects/risk.md) | C | - | - | M | C | - | leanix ← `archer-to-leanix-criticality` (W3, references); adonis ← `archer-to-adonis-grc` (W3) |
| [control](../objects/control.md) | - | - | - | M | C | - | adonis ← `archer-to-adonis-grc` (W3) |
| [policy](../objects/policy.md) planned (run 2) | - | - | - | M | C | - | adonis ← `archer-to-adonis-grc` (W3) |
| [finding](../objects/finding.md) planned (run 2) | C | C | - | M | - | - | leanix ← `archer-to-leanix-criticality` (W3, references); servicenow ← `archer-to-servicenow-findings` (W5) |
| [third-party-engagement](../objects/third-party-engagement.md) planned (run 2) | C | C | - | M | - | - | leanix ← `archer-to-leanix-criticality` (W3, references); servicenow ← `archer-to-servicenow-findings` (W5) |
| [business-impact-assessment](../objects/business-impact-assessment.md) planned (run 2) | - | - | - | M | - | - | no consumers; results travel as E1/E2 |

## 2. Attribute exceptions (3)

The attributes are defined once, in the object file of the master object (linked).
The row's `M` is the **attribute** master; it differs from the object master.

| Exception | leanix | servicenow | servicenow-cmdb | archer | adonis | clarity | Fed by (consumer ← flow, wave) |
|---|---|---|---|---|---|---|---|
| [E1](../objects/application.md#e1) business criticality, protection need (CIA), critical or important function flag on application and data-object (object master: leanix) | C | - | C | M | - | - | leanix ← `archer-to-leanix-criticality` (W3; read-only, relay only); servicenow-cmdb ← relay through `leanix-to-servicenow-cmdb-applications` (mapping in W1, values from W3; D7) |
| [E2](../objects/business-process.md#e2) criticality, RTO, RPO, MTPD on business-process (object master: adonis) | C | - | - | M | C | - | adonis ← `archer-to-adonis-grc` (W3); leanix ← `archer-to-leanix-criticality` (W3) |
| [E3](../objects/technology-product.md#e3) technology standard status and technology category on technology-product (object master: servicenow-cmdb) | M | - | C | - | - | - | servicenow-cmdb ← `leanix-to-servicenow-cmdb-applications` (W1) |

## 3. Relationship types (23)

From design D5. `M` = relationship master (D1.9), `C` = tool that receives the link
through a D8 flow. A relationship with no `C` is held only in its master tool, against
that tool's consumer copies of the endpoints.

| Relationship (file) | From → to | Card. | leanix | servicenow | servicenow-cmdb | archer | adonis | clarity | Fed by (consumer ← flow, wave) |
|---|---|---|---|---|---|---|---|---|---|
| [application-supports-capability](../relationships/application-supports-capability.md) | application → business-capability | n:m | M | - | C | - | - | - | servicenow-cmdb ← `leanix-to-servicenow-cmdb-applications` (W1) |
| [process-realizes-capability](../relationships/process-realizes-capability.md) | business-process → business-capability | n:m | C | - | - | - | M | - | leanix ← `adonis-to-leanix-processes` (W2) |
| [process-uses-application](../relationships/process-uses-application.md) | business-process → application | n:m | C | - | - | C | M | - | leanix ← `adonis-to-leanix-processes` (W2); archer ← `adonis-to-archer-processes` (W3) |
| [application-owned-by-org-unit](../relationships/application-owned-by-org-unit.md) | application → organizational-unit | n:m (owner / user) | M | - | - | C | - | - | archer ← `leanix-to-archer-architecture` (W3) |
| interface-connects-applications, planned (run 2) | interface → application | n:2 | M | - | - | C | - | - | archer ← `leanix-to-archer-architecture` (W3) |
| interface-transfers-data-object, planned (run 2) | interface → data-object | n:m | M | - | - | - | - | - | none |
| application-uses-data-object, planned (run 2) | application → data-object | n:m | M | - | C | - | - | - | servicenow-cmdb ← `leanix-to-servicenow-cmdb-applications` (W1) |
| [application-consumes-application-service](../relationships/application-consumes-application-service.md) | application → application-service | 1:n | C | - | M | C | - | - | leanix ← `servicenow-cmdb-to-leanix-technology` (W1); archer ← `servicenow-cmdb-to-archer-services` (W3) |
| application-service-depends-on-ci, planned (run 2) | application-service → infrastructure-ci | n:m | - | - | M | C | - | - | archer ← `servicenow-cmdb-to-archer-services` (W3) |
| ci-instance-of-technology-product, planned (run 2) | infrastructure-ci → technology-product | n:1 | - | - | M | - | - | - | none |
| [application-uses-technology-product](../relationships/application-uses-technology-product.md) | application → technology-product | n:m | C | - | M | - | - | - | leanix ← `servicenow-cmdb-to-leanix-technology` (W1) |
| technology-product-in-category, planned (run 2) | technology-product → technology-category | n:1 | M | - | C | - | - | - | servicenow-cmdb ← `leanix-to-servicenow-cmdb-applications` (W1) |
| [technology-product-from-vendor](../relationships/technology-product-from-vendor.md) | technology-product → vendor | n:1 | C | - | M | - | - | - | leanix ← `servicenow-cmdb-to-leanix-technology` (W1) |
| business-service-delivered-by-application-service, planned (run 2) | business-service → application-service | n:m | - | M | - | - | - | - | none |
| incident-affects-service, planned (run 2) | incident → business-service / application-service | n:m | - | M | - | C | - | - | archer ← `servicenow-to-archer-operations` (W3) |
| [risk-affects-object](../relationships/risk-affects-object.md) | risk → application / business-process / vendor / application-service | n:m | C | - | - | M | - | - | leanix ← `archer-to-leanix-criticality` (W3; placement of the risk reference, D12) |
| [control-mitigates-risk](../relationships/control-mitigates-risk.md) | control → risk | n:m | - | - | - | M | C | - | adonis ← `archer-to-adonis-grc` (W3; D12) |
| [control-embedded-in-process](../relationships/control-embedded-in-process.md) | control → business-process | n:m | - | - | - | C | M | - | archer ← `adonis-to-archer-processes` (W3) |
| finding-raised-on-object, planned (run 2) | finding → control / application / business-process / vendor | n:m | C | - | - | M | - | - | leanix ← `archer-to-leanix-criticality` (W3; placement of the finding reference, D12) |
| engagement-covers-vendor-service, planned (run 2) | third-party-engagement → vendor / business-service / application | n:m | C | - | - | M | - | - | leanix ← `archer-to-leanix-criticality` (W3; placement of the engagement reference, D12) |
| [initiative-affects-application](../relationships/initiative-affects-application.md) | initiative → application | n:m (add / change / retire) | M | - | - | - | - | C | clarity ← `leanix-to-clarity-architecture` (W4) |
| initiative-contributes-to-objective, planned (run 2) | initiative → strategic-objective | n:m | C | - | - | - | - | M | leanix ← `clarity-to-leanix-initiatives` (W4) |
| initiative-in-portfolio, planned (run 2) | initiative → portfolio (and demand → initiative) | n:1 | C | - | - | - | - | M | leanix ← `clarity-to-leanix-initiatives` (W4) |
