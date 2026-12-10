---
id: business-capability
name: Business capability
kind: object
master: leanix
consumers: [servicenow-cmdb, adonis, clarity, archer]
identifier: global capability id (the LeanIX fact sheet id)
design_ref: "design.md#d4-object-types-and-mastership"
status: target
---

# Business capability

## Definition

What the business is able to do, independent of how or by whom it is done: the
ArchiMate capability. EA owns the capability map (D4).

## Global key

- `identifier`: the global capability id. **LeanIX issues it** (D1.5). No other tool
  creates capabilities (D2).
- Consumers store the global id in a read-only field:

| Consumer | Field that holds the global id |
|---|---|
| servicenow-cmdb | to be confirmed, Q10 (set by the LeanIX connector, A9) |
| adonis | external key attribute on the capability class (primary) or the id column of the value list (fallback); name to be confirmed, Q14 (A20) |
| clarity | to be confirmed, Q3 |
| archer | to be confirmed, Q3 |

## Key attributes

| Attribute | Type | Master | Notes |
|---|---|---|---|
| Global capability id | id | leanix | See "Global key". |
| Name | text | leanix | |
| Parent capability | reference (business-capability) | leanix | The hierarchy of the capability map. |
| Lifecycle status | enum | leanix | Consumers mirror it; deletes are never propagated (D7). |

## Lifecycle

Defined and changed by EA in LeanIX. Consumers receive it read-only. A retired
capability keeps its id and gets a retired status.

## Native representation

| Tool | Native concept | Notes |
|---|---|---|
| leanix (master) | Business Capability fact sheet | Meta model v4 (4.1); unverified, see A1, A12. |
| servicenow-cmdb | CSDM business capability, table `cmdb_ci_business_capability` | Design and Planning domain, up to six levels (4.3). Consumer copy from the LeanIX connector (4.2); unverified, see A2, A9. |
| adonis | **Primary:** a configured object class "business capability" in a read-only consumer pool, created and updated only by `leanix-to-adonis-applications`, with the LeanIX id as external key (D12, Delta 2b). **Fallback** (library cannot be changed): a read-only value list of LeanIX capability ids and names, fed by the same flow (D12). The standard ADONIS library has no capability class; Product Model and Cross-Domain Model are rejected (4.5, D12) | Unverified, see A20; open question Q14 (blocks W2). If neither option is possible, see Q14 (would need re-approval). |
| clarity | To be confirmed (custom attribute or object) | Unverified, see A6, Q3. |
| archer | To be confirmed | Unverified, see A14, Q3. |

## Relationships

- [application-supports-capability](../relationships/application-supports-capability.md)
- [process-realizes-capability](../relationships/process-realizes-capability.md)
