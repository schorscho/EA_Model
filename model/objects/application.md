---
id: application
name: Application
kind: object
master: leanix
consumers: [servicenow-cmdb, adonis, archer, clarity]
identifier: global application id (the LeanIX fact sheet id)
design_ref: "design.md#d4-object-types-and-mastership"
status: target
---

# Application

## Definition

A logical software system that supports the business: the ArchiMate application
component. It is the **hinge object** between the logical architecture (LeanIX) and
what actually runs (ServiceNow CMDB), see design D3. Everything below it (application
service, infrastructure CIs, technology products) is mastered in ServiceNow CMDB.

## Global key

- `identifier`: the global application id. **LeanIX issues it** when the application
  is created there (D1.5, D3). No other tool may create an application (D2); a missing
  application is requested from LeanIX.
- Consumers store the global id in a read-only field:

| Consumer | Field that holds the global id |
|---|---|
| servicenow-cmdb | to be confirmed, Q10 (set by the LeanIX connector, A9) |
| adonis | to be confirmed, Q3 (attribute on the IT system object, A13) |
| archer | to be confirmed, Q3 (field on the application record, A14) |
| clarity | to be confirmed, Q8 (reference attribute, A15) |

- Back-reference: the ServiceNow `sys_id` of the matching business application record
  is written back to LeanIX as an external id so both records can be matched (D3).
  It is a key cross-reference, not an attribute exception.

## Key attributes

| Attribute | Type | Master | Notes |
|---|---|---|---|
| Global application id | id | leanix | See "Global key". |
| Name | text | leanix | |
| Lifecycle status | enum (plan, phase-in, active, phase-out, end of life) | leanix | Consumers mirror it. Retirement sets the status; deletes are never propagated (D7). |
| Owner and user organisational units | relationship | leanix | See [application-owned-by-org-unit](../relationships/application-owned-by-org-unit.md). |
| ServiceNow external id | id | servicenow-cmdb | Key cross-reference, not an attribute exception (D3, D6 lists only E1-E3). Written back to LeanIX by the connector of `leanix-to-servicenow-cmdb-applications` (planned (run 2)) at match time, i.e. the sys_id of the consumer record it created or matched (D3; unverified, see A9). |
| <a id="e1"></a>Business criticality | enum | archer | **Exception E1** (D6). BIA/ISMS result. Read-only in LeanIX, relayed to ServiceNow (D7). |
| Protection need (confidentiality, integrity, availability) | enum ×3 | archer | **Exception E1** (D6). As above. |
| Supports critical or important function | boolean | archer | **Exception E1** (D6). Needed only if a regulation such as DORA applies (A16, Q4). |

The E1 attributes are defined here once. Data object (`data-object`, planned (run 2))
carries the same E1 attributes and references this section.

Consumers may add attributes of their own only if they are not in this table (D2), for
example the ServiceNow support group on the business application record.

## Lifecycle

Created in LeanIX, usually in status *plan* or *phase-in*, often before anything exists
in the CMDB (D3). The ServiceNow business application record is created by the connector
from the LeanIX record; ITSM keeps using it as today. Retirement is set in LeanIX and
mirrored by all consumers. Planned technology for applications that do not run yet stays
in LeanIX as part of the initiative's architecture (D11).

## Native representation

| Tool | Native concept | Notes |
|---|---|---|
| leanix (master) | Application fact sheet | Meta model v4 (4.1). Subtypes *Deployment* and *Microservice* are optional and not used for this object. *Deployment* holds the read-only consumer copy of [application-service](application-service.md), linked by parent relation (D3, Delta 1a); unverified, see A12, A18. |
| servicenow-cmdb | CSDM business application, table `cmdb_ci_business_app` | Design and Planning domain (4.3). Consumer copy created by the LeanIX connector (4.2); unverified, see A2, A9. |
| adonis | IT system object in the IT System Model | Becomes a consumer pool, no creation in Adonis (D10); unverified, see A5, A13. |
| archer | Application record (core record) | Unverified, see A14. |
| clarity | Reference keyed by the global application id; if the *Application* investment type is used, it becomes such a reference | D10; unverified, see A15, Q8. |

## Relationships

- [application-supports-capability](../relationships/application-supports-capability.md)
- [process-uses-application](../relationships/process-uses-application.md)
- [application-owned-by-org-unit](../relationships/application-owned-by-org-unit.md)
- [application-consumes-application-service](../relationships/application-consumes-application-service.md)
- [application-uses-technology-product](../relationships/application-uses-technology-product.md)
- [risk-affects-object](../relationships/risk-affects-object.md)
- [initiative-affects-application](../relationships/initiative-affects-application.md)
- planned (run 2): interface-connects-applications, application-uses-data-object,
  finding-raised-on-object, engagement-covers-vendor-service
