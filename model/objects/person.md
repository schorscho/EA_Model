---
id: person
name: Person
kind: object
master: servicenow
consumers: [leanix, archer, clarity, adonis]
identifier: global person id (the ServiceNow user id)
design_ref: "design.md#d4-object-types-and-mastership"
status: target
---

# Person

## Definition

An individual who holds a role on any object of the model (owner, accountable, expert,
resource): the ArchiMate business actor in its individual sense.

## Origin and global key

- **External origin: IAM/HR** (A7, Q1). The feed into ServiceNow is outside the model
  (D1.10).
- **In-model master: ServiceNow**, the distribution point for the six tools (D1.10).
- `identifier`: the global person id. **ServiceNow issues it** as the user id (D1.5).
  No other of the six tools creates people (D2).
- Consumers store the global id in a read-only field:

| Consumer | Field that holds the global id |
|---|---|
| leanix | to be confirmed, Q3 (subscriptions map to ServiceNow users, 4.2) |
| archer | to be confirmed, Q3 (A14) |
| adonis | to be confirmed, Q3 (A13) |
| clarity | resource references the person key (D4); field to be confirmed, Q1. Fed from HR/IAM until then (external, A17) |

## Key attributes

| Attribute | Type | Master | Notes |
|---|---|---|---|
| Global person id | id | servicenow | See "Origin and global key". |
| Name | text | servicenow | Value originates in IAM/HR. |
| Organisational unit | reference (organizational-unit) | servicenow | |
| Status | enum (active, inactive) | servicenow | Consumers mirror it; deletes are never propagated (D7). |

## Lifecycle

Joiners, movers and leavers are handled in IAM/HR and reach the six tools through
ServiceNow. Clarity keeps its own HR/IAM feed until Q1 is answered (A17, D8).

## Native representation

| Tool | Native concept | Notes |
|---|---|---|
| servicenow (master) | User (`sys_user`) | Origin feed unverified, see A7. |
| leanix | User referenced by subscriptions on fact sheets | 4.2; unverified, see A9. |
| archer | Contact / user record | Unverified, see A14. |
| adonis | Person or performer in the Working Environment Model | 4.5; unverified, see A5. |
| clarity | Resource | Fed from HR/IAM today (external, A17); unverified, see A6. |
