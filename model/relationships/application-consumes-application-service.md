---
id: application-consumes-application-service
name: Application consumes application service
kind: relationship
from: application
to: application-service
cardinality: "1:n"
master: servicenow-cmdb
design_ref: "design.md#d5-relationship-types-and-mastership"
status: target
---

# Application consumes application service

## Meaning

The application runs as one or more application services (service instances, one per
environment or deployment). The service owner creates the link when creating the
service instance (D3, D5). This is the hinge link between the logical layer (LeanIX)
and the operational layer (ServiceNow CMDB). In ServiceNow the link points to the
consumer copy of the application.

Consumed by:
- leanix, through `servicenow-cmdb-to-leanix-technology` (wave 1);
- archer, through `servicenow-cmdb-to-archer-services` (wave 3).

Integration files planned (run 2). See the relationship table in
[matrix.md](../mastership/matrix.md).

## Native representation

| Tool | Native concept | Notes |
|---|---|---|
| servicenow-cmdb (master) | CSDM relationship "business application *Consumes* application service" between `cmdb_ci_business_app` and `cmdb_ci_service_auto` (`cmdb_rel_ci`) | 4.3; unverified, see A2. |
| leanix | Open: depends on the LeanIX representation of application-service, which design.md does not name | Raised as a design question in this run; unverified, see A12. |
| archer | Link between the application record and the IT asset / BIA dependency record | Unverified, see A14. |
