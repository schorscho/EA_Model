---
id: risk
name: Risk
kind: object
master: archer
consumers: [adonis, leanix]
identifier: global risk id (the Archer record id)
design_ref: "design.md#d4-object-types-and-mastership"
status: target
---

# Risk

## Definition

A possible event with a negative effect on the organisation's objectives, assessed for
likelihood and impact: the ArchiMate assessment in its risk sense. Risk owners work in
Archer (A4).

## Global key

- `identifier`: the global risk id. **Archer issues it** as the record id (D1.5). No
  other tool creates risks (D2). The Adonis Risk Pool becomes a consumer pool (D10).
- Consumers store the global id in a read-only field:

| Consumer | Field that holds the global id |
|---|---|
| adonis | to be confirmed, Q3 (attribute on the risk object, A13) |
| leanix | One read-only **String** field per affected fact sheet holding the global ids of all linked risks as a delimited list of Markdown links to the Archer record (D12, Delta 2a). There is no per-risk record in LeanIX. Field name to be confirmed, Q3; unverified, see A19 |

## Key attributes

| Attribute | Type | Master | Notes |
|---|---|---|---|
| Global risk id | id | archer | See "Global key". |
| Name | text | archer | |
| Risk owner | reference (person) | archer | Accountable role (D1.2). |
| Inherent and residual rating | enum | archer | |
| Status | enum | archer | Consumers mirror it; deletes are never propagated (D7). |

## Lifecycle

Identified, assessed and closed in Archer. Adonis receives risks read-only so process
owners see, through [control-mitigates-risk](../relationships/control-mitigates-risk.md),
which risk a control covers when they place controls in processes; any placement of
risks in Adonis models is local to Adonis and outside this model (D12). LeanIX receives risk references only, placed on the fact sheets
of the affected objects together with the link
[risk-affects-object](../relationships/risk-affects-object.md) (D12): a reference only makes
sense together with the object it is about.

## Native representation

| Tool | Native concept | Notes |
|---|---|---|
| archer (master) | Risk register record (IT Risk Management) | 4.4; unverified, see A4. |
| adonis | Risk object in the Risk Pool model type | 4.5; consumer pool (D10); unverified, see A5. |
| leanix | No fact sheet (meta model v4 has no risk fact sheet type, 4.1). Read-only custom fields on the Application, Business Context (process), Provider (vendor) and Deployment (application service) fact sheets (D12, Delta 2a): (1) **risk ids**: String, the Archer ids of all linked risks as a delimited list of Markdown links to Archer; (2) **highest residual rating**: Single Select, values = Archer residual rating scale; (3) **open risks**: Integer, count of linked risks not closed. All three are aggregated per fact sheet; per-risk details (name, owner, ratings per risk, status) stay in Archer and are reached through the link. Multiple Select is not used for ids (fixed value list, D12). The integration file may add at most one more named aggregate (D12) | D12 (Delta 1b). Written only by `archer-to-leanix-criticality` (planned (run 2)). Custom Risk fact sheet type rejected (D12 alt. a). Field names to be confirmed (Q3); unverified, see A12, A19. |

## Relationships

- [risk-affects-object](../relationships/risk-affects-object.md)
- [control-mitigates-risk](../relationships/control-mitigates-risk.md)
