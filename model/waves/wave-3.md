---
id: wave-3
name: Risk and criticality
kind: wave
design_ref: "design.md#6-wave-plan"
depends_on: [wave-1, wave-2]
---

# Wave 3: Risk and criticality

**Goal:** Archer consumes the inventory from its masters; criticality flows from Archer
(design section 6).

## What changes

- Archer receives read-only copies of [application](../objects/application.md),
  [business-capability](../objects/business-capability.md),
  [business-process](../objects/business-process.md),
  [organizational-unit](../objects/organizational-unit.md), [person](../objects/person.md),
  [vendor](../objects/vendor.md), [technology-product](../objects/technology-product.md),
  [application-service](../objects/application-service.md), and (planned (run 2))
  interface, data-object, process-role, location, business-service, technology-service,
  incident, infrastructure-ci.
- Archer receives the links
  [application-owned-by-org-unit](../relationships/application-owned-by-org-unit.md),
  [process-uses-application](../relationships/process-uses-application.md),
  [control-embedded-in-process](../relationships/control-embedded-in-process.md),
  [application-consumes-application-service](../relationships/application-consumes-application-service.md),
  and (planned (run 2)) interface-connects-applications, incident-affects-service,
  application-service-depends-on-ci.
- [risk](../objects/risk.md) and [control](../objects/control.md) (and `policy`,
  planned (run 2)) are mastered in Archer; the Adonis Risk and Control Pools become
  consumer pools (D10). Adonis also receives the link
  [control-mitigates-risk](../relationships/control-mitigates-risk.md) (D12, Delta 1c).
- LeanIX receives risk, finding and third-party engagement references as read-only fields
  on the affected fact sheets, together with the links
  [risk-affects-object](../relationships/risk-affects-object.md) and (planned (run 2))
  finding-raised-on-object, engagement-covers-vendor-service (D12, Delta 1b).
- Exceptions E1 and E2 start flowing: Archer → LeanIX (E1, E2), Archer → Adonis (E2),
  and E1 onwards to ServiceNow CMDB through the relay set up in wave 1 (D7).

## Integrations

| Change | Integration id | Objects |
|---|---|---|
| introduced | `leanix-to-archer-architecture` (planned (run 2)) | application, interface, data-object, business-capability; application-owned-by-org-unit, interface-connects-applications |
| introduced | `adonis-to-archer-processes` (planned (run 2)) | business-process, process-role; control-embedded-in-process, process-uses-application |
| introduced | `archer-to-leanix-criticality` (planned (run 2)) | E1, E2; risk, finding, third-party-engagement (references, D12); risk-affects-object, finding-raised-on-object, engagement-covers-vendor-service |
| introduced | `archer-to-adonis-grc` (planned (run 2)) | risk, control, policy; control-mitigates-risk; E2 |
| introduced | `servicenow-to-archer-operations` (planned (run 2)) | organizational-unit, person, vendor, location, business-service, technology-service, incident; incident-affects-service |
| introduced | `servicenow-cmdb-to-archer-services` (planned (run 2)) | application-service, infrastructure-ci, technology-product; application-consumes-application-service, application-service-depends-on-ci |
| retired | current asset feeds into Archer, and current risk/control maintenance in Adonis, if any (A8) | kept until the end of the wave, retired only after the new flows are live |

## Cut-over and fallback

- Expand: add the global id to the existing Archer records first; then run the new
  feeds in parallel. No Archer record is recreated, so assessment history is kept.
- Migrate: switch the Archer asset feeds to the new flows. Criticality is written to
  LeanIX only after the BIA owner confirms the mapping.
- Contract: retire the old Archer asset feeds at the end of the wave.
- Fallback: keep the old Archer asset feeds running until the end of the wave.

## Disruption assessment

**Medium to high.** Archer assessments reference assets, so re-keying must keep their
history. Contained by keying existing records instead of recreating them, and by the
BIA owner's confirmation before criticality goes live. Whether the "critical or
important function" flag and the DORA register are needed depends on Q4 (A16); contract
data location depends on Q12. Depends on A4, A14. Respect freeze periods (Q13).
