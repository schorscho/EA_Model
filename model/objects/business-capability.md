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
| adonis | to be confirmed, Q3 |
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
| adonis | **Open** (design question on D4/D5/4.5 pending, review-1 F2): the model types listed in 4.5 have no dedicated capability model type or class, and no assumption yet covers which Adonis concept holds the consumer copy | No assumption in design section 3 covers it yet; Q3. Load-bearing for W2. |
| clarity | To be confirmed (custom attribute or object) | Unverified, see A6, Q3. |
| archer | To be confirmed | Unverified, see A14, Q3. |

## Relationships

- [application-supports-capability](../relationships/application-supports-capability.md)
- [process-realizes-capability](../relationships/process-realizes-capability.md)
