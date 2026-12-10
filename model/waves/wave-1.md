---
id: wave-1
name: Application hinge
kind: wave
design_ref: "design.md#6-wave-plan"
depends_on: [wave-0]
---

# Wave 1: Application hinge

**Goal:** LeanIX masters applications and capabilities; ServiceNow CMDB masters
technology products and application services (design section 6, D3).

## What changes

- [application](../objects/application.md) and
  [business-capability](../objects/business-capability.md) are mastered in LeanIX; the
  ServiceNow business application and capability records become read-only consumer copies.
  `data-object` and `technology-category` (planned (run 2)) follow the same way.
- [technology-product](../objects/technology-product.md) and
  [application-service](../objects/application-service.md) are mastered in ServiceNow CMDB
  and reach LeanIX read-only (D9.1).
- Relationships switched to their masters:
  [application-supports-capability](../relationships/application-supports-capability.md),
  [application-consumes-application-service](../relationships/application-consumes-application-service.md),
  [application-uses-technology-product](../relationships/application-uses-technology-product.md),
  [technology-product-from-vendor](../relationships/technology-product-from-vendor.md);
  planned (run 2): application-uses-data-object, technology-product-in-category.
- Exception E3 (standard status, technology category) flows LeanIX → ServiceNow CMDB.
  The E1 field mapping LeanIX → ServiceNow CMDB is set up as a relay; values arrive only
  from wave 3, when Archer starts sending them (D7).

## Integrations

| Change | Integration id | Objects |
|---|---|---|
| introduced | `leanix-to-servicenow-cmdb-applications` (planned (run 2)) | application, business-capability, data-object, technology-category; application-supports-capability, application-uses-data-object, technology-product-in-category; E1 (relay), E3 |
| introduced | `servicenow-cmdb-to-leanix-technology` (planned (run 2)) | technology-product, application-service; application-consumes-application-service, application-uses-technology-product, technology-product-from-vendor |
| retired | current feeds and manual maintenance of applications and capabilities into ServiceNow, and of IT components into LeanIX, if any (A8) | retired only after the reconciliation report is clean (contract step) |

Both flows assume the SAP LeanIX ServiceNow integration is licensed (A9, Q10). If not,
this wave needs a custom integration, and its detailed design changes.

## Cut-over and fallback

- Expand: before the first sync, match existing `cmdb_ci_business_app` records to LeanIX
  applications by name and owner and store both ids (D3). Run the connector in
  *Additive* sync mode (no deletes, 4.2).
- Migrate: parallel run until the reconciliation report is clean; then make the fed
  fields read-only in ServiceNow and in LeanIX respectively.
- Contract: retire manual maintenance last.
- Fallback: switch the connector off. The ServiceNow records stay as they are, and ITSM
  keeps working on them. If this happens after the migrate step, re-open write rights on
  the fed fields in ServiceNow CMDB and in LeanIX respectively, and resume manual
  maintenance there until the connector is back.

## Disruption assessment

**Highest of all waves.** ITSM incidents and changes reference business applications.
Contained by key matching before the first sync, Additive mode, a parallel run, and
switching write rights only after reconciliation. Depends on A1, A2, A9, A10, A12, A18
(LeanIX Deployment subtype for application services, D3) and
on tool owner sign-off (Q5). Respect freeze periods (Q13).
