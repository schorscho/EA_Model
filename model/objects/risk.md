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
| leanix | read-only risk reference field on the fact sheet of each affected object (D12); field name to be confirmed, Q3 (A19) |

## Key attributes

| Attribute | Type | Master | Notes |
|---|---|---|---|
| Global risk id | id | archer | See "Global key". |
| Name | text | archer | |
| Risk owner | reference (person) | archer | Accountable role (D1.2). |
| Inherent and residual rating | enum | archer | |
| Status | enum | archer | Consumers mirror it; deletes are never propagated (D7). |

## Lifecycle

Identified, assessed and closed in Archer. Adonis receives risks read-only to place
them in process models. LeanIX receives risk references only, placed on the fact sheets
of the affected objects together with the link
[risk-affects-object](../relationships/risk-affects-object.md) (D12): a reference only makes
sense together with the object it is about.

## Native representation

| Tool | Native concept | Notes |
|---|---|---|
| archer (master) | Risk register record (IT Risk Management) | 4.4; unverified, see A4. |
| adonis | Risk object in the Risk Pool model type | 4.5; consumer pool (D10); unverified, see A5. |
| leanix | No fact sheet (meta model v4 has no risk fact sheet type, 4.1). Read-only reference field on the Application, Business Context (process), Provider (vendor) and Deployment (application service) fact sheets: global risk id plus the few attributes LeanIX reports need (e.g. name, residual rating, status), per D1.6 | D12 (Delta 1b). Written only by `archer-to-leanix-criticality` (planned, run 2). Custom Risk fact sheet type rejected (D12 alt. a). Field names to be confirmed (Q3); unverified, see A12, A19. |

## Relationships

- [risk-affects-object](../relationships/risk-affects-object.md)
- [control-mitigates-risk](../relationships/control-mitigates-risk.md)
