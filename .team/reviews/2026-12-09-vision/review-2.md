# Review 2: 2026-12-09-vision
Cycle: 2 of 3 · Files reviewed: 9 changed (3 objects, 2 relationships, waves 1-4) plus matrix cross-check · Verdict: approved

Scope as in review-1 (msg 3, msg 9), plus Delta 2a/2b (DESIGN ANSWER msg 13, design.md
"Changes after approval", D12, 4.1, 4.5, A19, A20, Q14; no approval needed, representation
only). Run-2 references marked "planned (run 2)" are not findings.

Checked and found correct (no finding): Delta 2a applied as written in risk.md (Global key
table, native representation: String id field as Markdown links, Single Select highest
residual rating, Integer open-risk count, details stay in Archer, Multiple Select not used for
ids, at most one more named aggregate) and risk-affects-object.md (n:m held by one field per
fact sheet, A18/A19 cited). Delta 2b applied as written in business-capability.md (primary
configured class in consumer pool, fallback value list, Product Model and Cross-Domain Model
rejected, A20, Q14) and process-realizes-capability.md (relation or multi-value attribute,
process owner edits in Adonis, master stays Adonis). Matrix unchanged and still agrees with
all changed files (business-capability row, process-realizes-capability row; no mastership or
consumer change in Delta 2). Front matter of changed files unchanged and valid; all
`design_ref` anchors resolve; A18, A19, A20, Q14 exist in design.md sections 3 and 8.

## Findings
| # | Severity | Category | File | Finding | Expected |
|---|---|---|---|---|---|
| F9 | minor | disruption | model/waves/wave-2.md (Cut-over and fallback) | Analogous to the ordering now stated in wave-3 (step 2): `adonis-to-leanix-processes` carries `process-uses-application` and `process-realizes-capability`, which LeanIX can only resolve once the Adonis IT System pool objects and capability class objects carry LeanIX ids. The expand step runs all new flows in parallel and the migrate step matches the IT System pool, but no ordering is stated, and links pointing at frozen (unmatched) IT System objects are not addressed. Not required by design section 6 W2 row, so minor. | Add one line: `adonis-to-leanix-processes` sends links by LeanIX id only after `leanix-to-adonis-applications` is live and the IT System pool and capability objects are keyed; links to frozen pool objects are not sent. May be deferred to run 2 with the integration files. |

## Prior findings
| # | From review | Status (fixed / open / disputed) | Note |
|---|---|---|---|
| F1 | review-1 | fixed | risk.md and risk-affects-object.md now use the Delta 2a pattern (one read-only String id field plus named aggregates per fact sheet). Realizable with LeanIX custom field types String / Single Select / Integer and "Is read-only" ([Fact Sheet Fields](https://docs-eam.leanix.net/docs/fact-sheet-fields), as cited in design 4.1). |
| F2 | review-1 | fixed | Adonis concept named per Delta 2b (configured class, attribute fallback), A20 and Q14 cited in business-capability.md, process-realizes-capability.md and wave-2 (expand step and disruption assessment; Q14 marked as blocking W2). Feasibility rests on unverified A20, which is correctly marked unverified with an open question. |
| F3 | review-1 | fixed | wave-3 has an Adonis-side expand / migrate (3 steps) / contract / fallback: match by name and owner, freeze unmatched, keep placements, `archer-to-adonis-grc` reconciled before `adonis-to-archer-processes` sends placements by Archer id, re-open write rights on fallback. |
| F4 | review-1 | fixed | Fallbacks in wave-1 to wave-4 now re-open write rights on fed fields and resume manual maintenance after migrate. |
| F5 | review-1 | fixed | A18 in wave-1 dependencies; A18 and A19 in wave-3; wave-3 LeanIX expand creates the GRC reference fields, Adonis expand creates the control-risk relation. |
| F6 | review-1 | fixed | application.md names the connector of `leanix-to-servicenow-cmdb-applications` as writer of the sys_id at match time (D3, A9). |
| F7 | review-1 | fixed | risk.md lifecycle rephrased per D12; no risk-in-process link implied. |
| F8 | review-1 | fixed | wave-2 has a ServiceNow CMDB migrate step (match if records exist, store Adonis id, freeze unmatched, then read-only; pending A2/Q3). |

## Summary
All eight review-1 findings are fixed; Delta 2a and 2b are applied as written and the matrix
still agrees with every changed file. One new minor finding (F9, wave-2 flow ordering), which
may be deferred to run 2. No blocking or major findings remain: approved in cycle 2.
