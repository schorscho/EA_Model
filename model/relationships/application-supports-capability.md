---
id: application-supports-capability
name: Application supports capability
kind: relationship
from: application
to: business-capability
cardinality: "n:m"
master: leanix
design_ref: "design.md#d5-relationship-types-and-mastership"
status: target
---

# Application supports capability

## Meaning

The application provides IT support for the business capability. EA maintains the
mapping as part of the capability map (D5).

Consumed by: servicenow-cmdb, through `leanix-to-servicenow-cmdb-applications`
(wave 1; integration file planned (run 2)). See the relationship table in
[matrix.md](../mastership/matrix.md).

## Native representation

| Tool | Native concept | Notes |
|---|---|---|
| leanix (master) | Relation between Application and Business Capability fact sheets | 4.1; unverified, see A1, A12. |
| servicenow-cmdb | CSDM relationship "business capability *Provides* business application" between `cmdb_ci_business_capability` and `cmdb_ci_business_app` | 4.3. The CSDM relation points the other way (capability to application); the connector maps the direction. Unverified, see A2, A9. |
