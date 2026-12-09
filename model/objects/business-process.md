---
id: business-process
name: Business process
kind: object
master: adonis
consumers: [leanix, archer, servicenow-cmdb]
identifier: global process id (the Adonis object id)
design_ref: "design.md#d4-object-types-and-mastership"
status: target
---

# Business process

## Definition

A sequence of business activities that produces a result for a customer or for the
organisation: the ArchiMate business process. Process owners model processes in
Adonis (A5).

## Global key

- `identifier`: the global process id. **Adonis issues it** (D1.5). No other tool
  creates processes (D2).
- Consumers store the global id in a read-only field:

| Consumer | Field that holds the global id |
|---|---|
| leanix | to be confirmed, Q3 (field on the Business Context fact sheet, A12) |
| archer | to be confirmed, Q3 (field on the business process record, A14) |
| servicenow-cmdb | to be confirmed, Q3 |

## Key attributes

| Attribute | Type | Master | Notes |
|---|---|---|---|
| Global process id | id | adonis | See "Global key". |
| Name | text | adonis | |
| Parent process (landscape level) | reference (business-process) | adonis | Position in the process landscape. |
| Process owner | reference (person) | adonis | Accountable role (D1.2). |
| Lifecycle status | enum | adonis | Consumers mirror it; deletes are never propagated (D7). |
| <a id="e2"></a>Criticality | enum | archer | **Exception E2** (D6). BIA result. Read-only in Adonis and LeanIX. |
| RTO (recovery time objective) | duration | archer | **Exception E2** (D6). |
| RPO (recovery point objective) | duration | archer | **Exception E2** (D6). |
| MTPD (maximum tolerable period of disruption) | duration | archer | **Exception E2** (D6). |

## Lifecycle

Modeled and released by the process owner in Adonis. Process publishing in Adonis is
not changed by this model (W2). Retirement is set in Adonis and mirrored by consumers.

## Native representation

| Tool | Native concept | Notes |
|---|---|---|
| adonis (master) | Process in the Process Landscape and Business Process Diagram model types | 4.5; unverified, see A5, A13. |
| leanix | Business Context fact sheet, subtype Process | Meta model v4 (4.1); unverified, see A12. |
| archer | Business process record (core record) | Unverified, see A14. |
| servicenow-cmdb | CSDM business process, table `cmdb_ci_business_process` | Whether the table is used here is unverified, see A2, Q3. |

## Relationships

- [process-realizes-capability](../relationships/process-realizes-capability.md)
- [process-uses-application](../relationships/process-uses-application.md)
- [risk-affects-object](../relationships/risk-affects-object.md)
- [control-embedded-in-process](../relationships/control-embedded-in-process.md)
- planned (run 2): finding-raised-on-object
