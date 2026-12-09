---
id: process-uses-application
name: Process uses application
kind: relationship
from: business-process
to: application
cardinality: "n:m"
master: adonis
design_ref: "design.md#d5-relationship-types-and-mastership"
status: target
---

# Process uses application

## Meaning

A step of the business process is performed with the application. It is modeled in
process steps by the process owner (A5, D5). The relationship master (Adonis) differs
from the application master (LeanIX), see D1.9 and D9.3.

Consumed by:
- leanix, through `adonis-to-leanix-processes` (wave 2);
- archer, through `adonis-to-archer-processes` (wave 3), directly from its master and
  not through LeanIX (D8 note).

Integration files planned (run 2). See the relationship table in
[matrix.md](../mastership/matrix.md).

## Native representation

| Tool | Native concept | Notes |
|---|---|---|
| adonis (master) | IT system (consumer pool object) referenced by an activity in a Business Process Diagram | 4.5; unverified, see A5, A13. |
| leanix | Relation between Application and Business Context (subtype Process) fact sheets | Consumer copy (D5); unverified, see A12. |
| archer | Link between the business process record and the application record | Unverified, see A14. |
