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
| leanix | to be confirmed, Q3 (reference only, D8) |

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
them in process models. LeanIX receives risk references only (D8).

## Native representation

| Tool | Native concept | Notes |
|---|---|---|
| archer (master) | Risk register record (IT Risk Management) | 4.4; unverified, see A4. |
| adonis | Risk object in the Risk Pool model type | 4.5; consumer pool (D10); unverified, see A5. |
| leanix | Open: meta model v4 has no risk fact sheet type (4.1); design.md does not name the representation of the reference | Raised as a design question in this run; unverified, see A12. |

## Relationships

- [risk-affects-object](../relationships/risk-affects-object.md)
- [control-mitigates-risk](../relationships/control-mitigates-risk.md)
