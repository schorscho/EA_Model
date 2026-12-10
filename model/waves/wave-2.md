---
id: wave-2
name: Process alignment
kind: wave
design_ref: "design.md#6-wave-plan"
depends_on: [wave-1]
---

# Wave 2: Process alignment

**Goal:** Adonis masters business processes and the process-application link
(design section 6).

## What changes

- [business-process](../objects/business-process.md) is mastered in Adonis and reaches
  LeanIX and ServiceNow CMDB read-only.
- [process-uses-application](../relationships/process-uses-application.md) and
  [process-realizes-capability](../relationships/process-realizes-capability.md) are
  mastered in Adonis and reach LeanIX (D9.3).
- The Adonis IT System Model becomes a consumer pool for
  [application](../objects/application.md); capabilities and `data-object`
  (planned (run 2)) also reach Adonis read-only (D10).
- [organizational-unit](../objects/organizational-unit.md) and
  [person](../objects/person.md) reach Adonis from ServiceNow.

## Integrations

| Change | Integration id | Objects |
|---|---|---|
| introduced | `leanix-to-adonis-applications` (planned (run 2)) | application, business-capability, data-object |
| introduced | `adonis-to-leanix-processes` (planned (run 2)) | business-process; process-uses-application, process-realizes-capability |
| introduced | `servicenow-to-adonis-organization` (planned (run 2)) | organizational-unit, person |
| introduced | `adonis-to-servicenow-cmdb-processes` (planned (run 2)) | business-process |
| retired | current feeds or manual maintenance of processes into LeanIX and ServiceNow, and of IT systems and organisation into Adonis, if any (A8) | retired only after the new flows are live (contract step) |

Adonis-LeanIX is a custom REST integration; there is no BOC connector for LeanIX (A13).
Whether an iPaaS carries it is open (Q11).

## Cut-over and fallback

- Expand: in Adonis, configure the read-only "business capability" class in a consumer
  pool and the relation from processes to it, or, if Q14 rules out a library change,
  the read-only capability value list and the multi-value reference attribute on the
  process (D12, Delta 2b; unverified, see A20). Then run the new flows in parallel,
  read-only.
- Migrate: match Adonis IT System pool objects to LeanIX application ids. Unmatched pool
  objects are frozen, not deleted. Then switch the LeanIX process contexts to read-only.
- Migrate (ServiceNow CMDB side): whether ServiceNow already holds business process
  records is unknown (A2, Q3). If it does, match them to Adonis process ids by name and
  owner before `adonis-to-servicenow-cmdb-processes` writes, store the Adonis id,
  freeze unmatched records instead of deleting them, and then make the fed fields
  read-only. If none exist, the flow creates the records and nothing is matched.
- Contract: retire manual maintenance of process contexts in LeanIX and of process
  records in ServiceNow CMDB, if any.
- Fallback: the Adonis pool stays as is; LeanIX process contexts stay manual. If a flow
  is switched off after the migrate step, re-open write rights on the fed fields in the
  consumer (LeanIX process contexts, ServiceNow process records, Adonis IT System pool)
  and resume manual maintenance there until the flow is back.

## Disruption assessment

**Medium.** Process publishing in Adonis is not touched. The risk is in matching the
IT System pool; it is contained by freezing unmatched objects. Depends on A5, A12, A13,
and A20 (configured Adonis capability class, or the attribute fallback, which
[process-realizes-capability](../relationships/process-realizes-capability.md) needs;
D12, Delta 2b). Q14 blocks this wave: the Adonis owner must confirm the class or the
fallback before W2 starts. Respect freeze periods (Q13).
