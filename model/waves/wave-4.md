---
id: wave-4
name: Portfolio
kind: wave
design_ref: "design.md#6-wave-plan"
depends_on: [wave-1]
---

# Wave 4: Portfolio

**Goal:** Clarity investments are visible in LeanIX; architecture impact is visible in
Clarity (design section 6). Can run in parallel with waves 2 and 3.

## What changes

- [initiative](../objects/initiative.md) (and `strategic-objective`, `portfolio`,
  `demand`, planned (run 2)) reach LeanIX read-only from Clarity. LeanIX keeps two to
  three aggregated initiative levels (4.1).
- [initiative-affects-application](../relationships/initiative-affects-application.md)
  is mastered in LeanIX and reaches Clarity, together with
  [application](../objects/application.md) and
  [business-capability](../objects/business-capability.md).
- Archer receives initiatives for project risk scope.
- Clarity *Application* and *Service* investment types, if used, become references keyed
  by the LeanIX or ServiceNow id (D10, A15, Q8).

## Integrations

| Change | Integration id | Objects |
|---|---|---|
| introduced | `clarity-to-leanix-initiatives` (planned (run 2)) | strategic-objective, portfolio, demand, initiative; initiative-contributes-to-objective, initiative-in-portfolio |
| introduced | `leanix-to-clarity-architecture` (planned (run 2)) | application, business-capability; initiative-affects-application |
| introduced | `clarity-to-archer-initiatives` (planned (run 2)) | initiative |
| retired | current feeds or manual maintenance of initiatives into LeanIX, and of applications into Clarity, if any (A8) | retired only after the new flows are live (contract step) |

Clarity has no vendor connector to LeanIX; these are custom integrations (4.6, Q11).
Clarity keeps its own HR/IAM and ERP feeds for people, organisational units and vendors
(external, A7, A17) until Q1 decides otherwise.

## Cut-over and fallback

- Expand: run the new flows in parallel, read-only; add the reference fields in Clarity.
- Migrate: match existing LeanIX Initiative fact sheets to Clarity investment ids; then
  make them read-only in LeanIX.
- Contract: retire manual initiative maintenance in LeanIX.
- Fallback: switch the flows off; LeanIX initiatives stay manual, and Clarity is
  unchanged except for the added references. If this happens after the migrate step,
  re-open write rights on the fed fields in the consumer (LeanIX initiatives, Clarity
  references, Archer initiative records) and resume manual maintenance there until the
  flows are back.

## Disruption assessment

**Low to medium.** Financial reporting in Clarity is not touched; only references are
added. Cut-over must respect the budget-cycle freeze (Q13). Depends on A6, A15, A17 and
on Q6 (Clarity as objective master).
