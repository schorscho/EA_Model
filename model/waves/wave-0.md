---
id: wave-0
name: Foundations
kind: wave
design_ref: "design.md#6-wave-plan"
depends_on: []
---

# Wave 0: Foundations

**Goal:** global keys, read-only rules and shared reference data (design section 6).

## What changes

- Every master starts issuing the global key of its objects, and every consumer gets
  a read-only field for it (D1.5, R5). The field names are listed per object in
  `model/objects/` and are mostly "to be confirmed" (Q3).
- The conflict rule "master wins, consumer fields are read-only" (D2) is agreed with the
  tool owners (Q5). Fields are made read-only per object in the wave that switches its
  master.
- ServiceNow becomes the in-model distribution point for reference data (D1.10):
  [organizational-unit](../objects/organizational-unit.md), [person](../objects/person.md),
  [vendor](../objects/vendor.md), and `support-group`, `location`, `business-service`
  (planned (run 2)) flow to LeanIX.

## Integrations

| Change | Integration id | Objects |
|---|---|---|
| introduced | `servicenow-to-leanix-reference-data` (planned (run 2)) | organizational-unit, person, support-group, vendor, location, business-service |
| retired | current feeds of these objects into LeanIX, if any (A8) | retired only after the new flow is live (contract step) |

## Cut-over and fallback

- Expand: add the global id fields; run the new flow in parallel with any current
  feed or manual maintenance, read-only.
- Migrate: match existing LeanIX Organization, Provider and user records to the
  ServiceNow keys; then make the fed fields read-only in LeanIX.
- Contract: retire the current feeds or manual paths, if any.
- Fallback: switch the new flow off. No existing field has changed, so LeanIX keeps
  working as before.

## Disruption assessment

**Low.** Additive only: new id fields, no existing field and no existing integration
changes. The external origins (HR, IAM, ERP, A7) are not touched (Q1). Respect freeze
periods (Q13).
