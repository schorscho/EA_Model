---
id: control
name: Control
kind: object
master: archer
consumers: [adonis]
identifier: global control id (the Archer record id)
design_ref: "design.md#d4-object-types-and-mastership"
status: target
---

# Control

## Definition

A measure that reduces a risk, with an owner and a test regime. Control owners and
control testing live in Archer (D4). Where the control sits in a process is a separate
fact, mastered in Adonis: see
[control-embedded-in-process](../relationships/control-embedded-in-process.md) (D9.5).

## Global key

- `identifier`: the global control id. **Archer issues it** as the record id (D1.5).
  No other tool creates controls (D2). The Adonis Control Pool becomes a consumer pool
  (D4, D10).
- Consumers store the global id in a read-only field:

| Consumer | Field that holds the global id |
|---|---|
| adonis | to be confirmed, Q3 (attribute on the control object, A13) |

## Key attributes

| Attribute | Type | Master | Notes |
|---|---|---|---|
| Global control id | id | archer | See "Global key". |
| Name | text | archer | |
| Control owner | reference (person) | archer | Accountable role (D1.2). |
| Test result / effectiveness | enum | archer | |
| Status | enum | archer | Consumers mirror it; deletes are never propagated (D7). |

## Lifecycle

Defined, tested and retired in Archer. Adonis receives controls read-only so that
process owners can place them in process flows.

## Native representation

| Tool | Native concept | Notes |
|---|---|---|
| archer (master) | Control record in the IT control repository | 4.4; unverified, see A4. |
| adonis | Control object in the Control Pool model type | 4.5; consumer pool (D10); unverified, see A5. |

## Relationships

- [control-mitigates-risk](../relationships/control-mitigates-risk.md)
- [control-embedded-in-process](../relationships/control-embedded-in-process.md)
- planned (run 2): finding-raised-on-object
