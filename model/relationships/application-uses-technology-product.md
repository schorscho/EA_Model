---
id: application-uses-technology-product
name: Application uses technology product
kind: relationship
from: application
to: technology-product
cardinality: "n:m"
master: servicenow-cmdb
design_ref: "design.md#d5-relationship-types-and-mastership"
status: target
---

# Application uses technology product

## Meaning

The running application is built on or runs on the technology product. The link is
**derived** in ServiceNow through the chain application → application service →
infrastructure CI → technology product (D5, 4.2). It is not maintained by hand.

Scope: live technology only. Planned technology for applications that do not run yet
(LeanIX lifecycle plan/phase-in) is part of the initiative's target architecture in
LeanIX and is **not** an instance of this relationship (D11). Once the application
service exists, this derived relationship takes over.

Consumed by: leanix, through `servicenow-cmdb-to-leanix-technology` (wave 1;
integration file planned (run 2)). See the relationship table in
[matrix.md](../mastership/matrix.md).

## Native representation

| Tool | Native concept | Notes |
|---|---|---|
| servicenow-cmdb (master) | Path over `cmdb_rel_ci`: business application → service instance → CI → product model | 4.2. The intermediate steps (`application-service-depends-on-ci`, `ci-instance-of-technology-product`) are planned (run 2). Unverified, see A2, A10. |
| leanix | Relation between Application and IT Component fact sheets, filled by the connector through a graph rule constraint | 4.2; unverified, see A9, A12. |
