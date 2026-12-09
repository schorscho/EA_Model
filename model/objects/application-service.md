---
id: application-service
name: Application service
kind: object
master: servicenow-cmdb
consumers: [leanix, archer]
identifier: global application service id (the ServiceNow CI sys_id)
design_ref: "design.md#d4-object-types-and-mastership"
status: target
---

# Application service

## Definition

A running instance of an application in a given environment, with its operational
dependencies on infrastructure: the CSDM service instance (formerly "application
service"). Service owners create it; it is the bridge from the logical application to
the infrastructure (D3, D4).

## Global key

- `identifier`: the global application service id. **ServiceNow CMDB issues it** as the
  CI `sys_id` (D1.5). No other tool creates application services (D2).
- Consumers store the global id in a read-only field:

| Consumer | Field that holds the global id |
|---|---|
| leanix | external id on the *Deployment* fact sheet (D3, Delta 1a); field name to be confirmed, Q10 (A9, A18) |
| archer | to be confirmed, Q3 (A14) |

## Key attributes

| Attribute | Type | Master | Notes |
|---|---|---|---|
| Global application service id | id | servicenow-cmdb | See "Global key". |
| Name | text | servicenow-cmdb | |
| Environment | enum (e.g. production, test) | servicenow-cmdb | |
| Service owner | reference (person) | servicenow-cmdb | Accountable role (D1.2). |
| Operational status | enum | servicenow-cmdb | Consumers mirror it; deletes are never propagated (D7). |

## Lifecycle

Created by the service owner in ServiceNow when the application goes live in an
environment. From then on the derived relationship
[application-uses-technology-product](../relationships/application-uses-technology-product.md)
replaces the planned technology held in LeanIX (D11).

## Native representation

| Tool | Native concept | Notes |
|---|---|---|
| servicenow-cmdb (master) | CSDM service instance, table `cmdb_ci_service_auto` | 4.3; CSDM adoption level unverified, see A2. |
| leanix | Application fact sheet of subtype *Deployment*, read-only consumer copy | D3 (Delta 1a), 4.1. Created and updated only by `servicenow-cmdb-to-leanix-technology` (planned, run 2); global id as external id. D3 alternative (b) rejects Deployment only as a **master**. Subtype enablement unverified, see A18; fallback if it cannot be enabled: read-only multi-value field on the Application with the service instance ids (D3). |
| archer | IT asset / BIA dependency record | 4.4; record type unverified, see A14. |

## Relationships

- [application-consumes-application-service](../relationships/application-consumes-application-service.md)
- [risk-affects-object](../relationships/risk-affects-object.md)
- planned (run 2): application-service-depends-on-ci,
  business-service-delivered-by-application-service, incident-affects-service
