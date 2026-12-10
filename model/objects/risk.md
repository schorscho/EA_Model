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
| leanix | **Open** (design question on D12 pending, review-1 F1): a read-only field on the fact sheet of each affected object (D12) that must hold n risk ids per fact sheet; field type and name to be confirmed, Q3 (A19) |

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
| leanix | No fact sheet (meta model v4 has no risk fact sheet type, 4.1). Read-only reference field(s) on the Application, Business Context (process), Provider (vendor) and Deployment (application service) fact sheets (D12). **Open:** how n risks per fact sheet, each with its id and the few attributes LeanIX reports need (D12, D1.6), fit LeanIX field types is pending a design question on D12 (review-1 F1) | D12 (Delta 1b). Written only by `archer-to-leanix-criticality` (planned (run 2)). Custom Risk fact sheet type rejected (D12 alt. a). Field names to be confirmed (Q3); unverified, see A12, A19. |

## Relationships

- [risk-affects-object](../relationships/risk-affects-object.md)
- [control-mitigates-risk](../relationships/control-mitigates-risk.md)
