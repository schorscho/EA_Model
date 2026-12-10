---
id: application-owned-by-org-unit
name: Application owned by organisational unit
kind: relationship
from: application
to: organizational-unit
cardinality: "n:m (role: owner / user)"
master: leanix
design_ref: "design.md#d5-relationship-types-and-mastership"
status: target
---

# Application owned by organisational unit

## Meaning

The organisational unit owns or uses the application. The role (owner or user) is an
attribute of the link. Ownership and usage are documented with the application (D5).
LeanIX links to its read-only consumer copy of the organisational unit (fed in W0).

Consumed by: archer, through `leanix-to-archer-architecture` (wave 3; integration file
planned (run 2)). See the relationship table in [matrix.md](../mastership/matrix.md).

## Native representation

| Tool | Native concept | Notes |
|---|---|---|
| leanix (master) | Relation between Application and Organization fact sheets, role as relation attribute | 4.1, D10; how the owner/user role is held is unverified, see A12. |
| archer | Reference from the application record to the business unit record | Unverified, see A14. |
