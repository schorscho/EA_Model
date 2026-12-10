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

**Archer side (asset inventory).**

- Expand: add the global id to the existing Archer records first; then run the new
  feeds in parallel. No Archer record is recreated, so assessment history is kept.
- Migrate: switch the Archer asset feeds to the new flows. Criticality is written to
  LeanIX only after the BIA owner confirms the mapping.
- Contract: retire the old Archer asset feeds at the end of the wave.
- Fallback: keep the old Archer asset feeds running until the end of the wave.

**LeanIX side (GRC references, E1, E2).**

- Expand: create the read-only GRC reference fields on the Application, Business Context,
  Provider and Deployment fact sheets (D12, Delta 2a: per GRC type one String id field
  plus named aggregates; for risk see [risk](../objects/risk.md); finding and
  third-party-engagement fields planned (run 2)) and the read-only E1/E2 fields.
  Unverified, see A18, A19.
- Migrate: `archer-to-leanix-criticality` fills them; E1/E2 only after the BIA owner's
  confirmation (above).

**Adonis side (Risk and Control Pools, D10).**

- Expand: create the read-only relation between Control Pool and Risk Pool objects
  (D12, unverified, see A19) and a field for the Archer global id on pool objects. Run
  `archer-to-adonis-grc` in parallel, read-only, without changing existing pool objects.
- Migrate, step 1: match existing Risk and Control Pool objects to Archer risks and
  controls by name and owner and store the Archer id on them. Pool objects without an
  Archer match are frozen, not deleted. Control placements in process diagrams are kept
  as they are, including placements of frozen controls; the control owner decides in
  Archer whether a frozen control becomes an Archer control (then it is matched) or its
  placement is removed by the process owner.
- Migrate, step 2: only when `archer-to-adonis-grc` is live and its reconciliation is
  clean (every placed control keyed or frozen) does `adonis-to-archer-processes` start
  sending `control-embedded-in-process` by Archer control id. Placements of frozen
  controls are not sent.
- Migrate, step 3: make the pools read-only in Adonis (no creation, D2, D10).
- Contract: retire risk and control maintenance in Adonis.
- Fallback: if `archer-to-adonis-grc` is switched off, the pools stay as they are; if
  this happens after step 3, re-open write rights on the pools and resume maintenance in
  Adonis until the flow is back. `adonis-to-archer-processes` keeps sending placements of
  controls that are already keyed.

**All consumers.** If any flow of this wave is switched off after its migrate step,
re-open write rights on the fed fields in the consumer and resume manual maintenance
there until the flow is back.

## Disruption assessment

**Medium to high.** Archer assessments reference assets, so re-keying must keep their
history. Contained by keying existing records instead of recreating them, and by the
BIA owner's confirmation before criticality goes live. Whether the "critical or
important function" flag and the DORA register are needed depends on Q4 (A16); contract
data location depends on Q12. The Adonis pool switch is contained by matching before
read-only, freezing unmatched objects and keeping existing placements. Depends on A4,
A14, A18 (Deployment fact sheets for application-service references), A19 (LeanIX
reference fields, Adonis control-risk relation). Respect freeze periods (Q13).
