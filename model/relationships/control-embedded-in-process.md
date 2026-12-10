---
id: control-embedded-in-process
name: Control embedded in process
kind: relationship
from: control
to: business-process
cardinality: "n:m"
master: adonis
design_ref: "design.md#d5-relationship-types-and-mastership"
status: target
---

# Control embedded in process

## Meaning

The control is performed at a given point of the business process. The process owner
places the control in the flow (D5, D9.5). Adonis links to its read-only consumer copy
of the control (fed in W3). Archer consumes the link to scope control testing.

Consumed by: archer, through `adonis-to-archer-processes` (wave 3; integration file
planned (run 2)). See the relationship table in [matrix.md](../mastership/matrix.md).

## Native representation

| Tool | Native concept | Notes |
|---|---|---|
| adonis (master) | Control object from the Control Pool referenced by an activity in a Business Process Diagram | 4.5; unverified, see A5. |
| archer | Link between the control record and the business process record | Unverified, see A4, A14. |
