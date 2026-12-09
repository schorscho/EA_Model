---
id: initiative-affects-application
name: Initiative affects application
kind: relationship
from: initiative
to: application
cardinality: "n:m (impact: add / change / retire)"
master: leanix
design_ref: "design.md#d5-relationship-types-and-mastership"
status: target
---

# Initiative affects application

## Meaning

The initiative adds, changes or retires the application. The impact type is an
attribute of the link. The architecture impact is an EA statement (D5), so the link is
mastered in LeanIX, against LeanIX's read-only consumer copy of the initiative (fed in
W4). Planned technology for affected applications is held in LeanIX in the same
initiative scope (D11), not in `application-uses-technology-product`.

Consumed by: clarity, through `leanix-to-clarity-architecture` (wave 4; integration file
planned (run 2)). See the relationship table in [matrix.md](../mastership/matrix.md).

## Native representation

| Tool | Native concept | Notes |
|---|---|---|
| leanix (master) | Relation between Initiative and Application fact sheets, impact as relation attribute | 4.1; how the impact type is held is unverified, see A12. |
| clarity | Reference on the project investment, keyed by the global application id | Unverified, see A6, A15, Q8. |
