---
id: wave-5
name: Contract and extensions
kind: wave
design_ref: "design.md#6-wave-plan"
depends_on: [wave-1, wave-2, wave-3, wave-4]
---

# Wave 5: Contract and extensions

**Goal:** retire the remaining legacy feeds and duplicate write paths; optional
extensions (design section 6).

## What changes

- ServiceNow receives `finding` and `third-party-engagement` (planned (run 2)) from
  Archer for remediation tracking.
- Remaining legacy feeds and duplicate write paths found in waves 0 to 4 are retired.
- Extension candidates, not modeled in this vision: CSDM 5 digital product, value
  streams, read-only use of ServiceNow Enterprise Architecture/APM (Q2, Q7).

## Integrations

| Change | Integration id | Objects |
|---|---|---|
| introduced | `archer-to-servicenow-findings` (planned (run 2)) | finding, third-party-engagement |
| retired | remaining current feeds of any object into a consumer, if any (A8) | only flows whose replacement has been live for at least one full cycle |

Once `context/` lists the current integrations, a later run turns these retirements
into integration files with `status: retired` (design section 6).

## Cut-over and fallback

- Expand: run `archer-to-servicenow-findings` in parallel with any current finding feed
  (the Archer ServiceNow integration can send data back to ServiceNow, 4.4).
- Contract: retire a legacy flow only after its replacement has been live for one full
  cycle.
- Fallback: re-enable the retired legacy flow; no master changes in this wave.

## Disruption assessment

**Low.** No mastership changes; retirements are gated by one full cycle of the
replacement. Respect freeze periods (Q13).
