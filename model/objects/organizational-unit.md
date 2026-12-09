---
id: organizational-unit
name: Organisational unit
kind: object
master: servicenow
consumers: [leanix, adonis, archer, clarity]
identifier: global organisational unit id (the ServiceNow sys_id)
design_ref: "design.md#d4-object-types-and-mastership"
status: target
---

# Organisational unit

## Definition

A unit of the organisation structure (e.g. division, department, business unit): the
ArchiMate business actor in its organisational sense.

## Origin and global key

- **External origin: HR** (A7, Q1). The HR feed into ServiceNow is outside the model
  (D1.10).
- **In-model master: ServiceNow**, the distribution point for the six tools (D1.10).
- `identifier`: the global organisational unit id. **ServiceNow issues it** as the
  record `sys_id` (D1.5). No other of the six tools creates organisational units (D2).
- Consumers store the global id in a read-only field:

| Consumer | Field that holds the global id |
|---|---|
| leanix | to be confirmed, Q3 (A9 if the connector carries it) |
| adonis | to be confirmed, Q3 (A13) |
| archer | to be confirmed, Q3 (A14) |
| clarity | not stored until Q1 decides: Clarity is fed from HR (external, A17) |

## Key attributes

| Attribute | Type | Master | Notes |
|---|---|---|---|
| Global organisational unit id | id | servicenow | See "Origin and global key". |
| Name | text | servicenow | Value originates in HR (A7). |
| Parent unit | reference (organizational-unit) | servicenow | Hierarchy as received from HR. |
| Head of unit | reference (person) | servicenow | |
| Status | enum (active, inactive) | servicenow | Consumers mirror it; deletes are never propagated (D7). |

## Lifecycle

Created and changed in HR, received by ServiceNow, distributed to the consumers.
Clarity keeps its own HR feed until Q1 is answered (A17, D8).

## Native representation

| Tool | Native concept | Notes |
|---|---|---|
| servicenow (master) | Department (`cmn_department`) and/or business unit (`business_unit`) | Which table holds the hierarchy here is unverified, see A7, Q1. |
| leanix | Organization fact sheet | Consumer of the organisational unit (D10, 4.1); unverified, see A12. |
| adonis | Organisational unit in the Working Environment Model | 4.5; unverified, see A5. |
| archer | Business unit record in the business hierarchy | Unverified, see A14. |
| clarity | Organisational structure of the resource pool | Fed from HR (external, A17); native concept unverified, see A6, Q3. |

## Relationships

- [application-owned-by-org-unit](../relationships/application-owned-by-org-unit.md)
