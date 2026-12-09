---
id: process-realizes-capability
name: Process realizes capability
kind: relationship
from: business-process
to: business-capability
cardinality: "n:m"
master: adonis
design_ref: "design.md#d5-relationship-types-and-mastership"
status: target
---

# Process realizes capability

## Meaning

The business process is (part of) how the organisation delivers the business
capability. The process owner decides which capability the process realizes (D5). The
relationship master (Adonis) differs from the capability master (LeanIX), see D1.9.
Adonis links to its read-only consumer copy of the capability.

Consumed by: leanix, through `adonis-to-leanix-processes` (wave 2; integration file
planned (run 2)). See the relationship table in [matrix.md](../mastership/matrix.md).

## Native representation

| Tool | Native concept | Notes |
|---|---|---|
| adonis (master) | Reference from the process to the capability consumer copy | The Adonis capability representation is open (see business-capability); unverified, see A5, A13. |
| leanix | Relation between Business Context (subtype Process) and Business Capability fact sheets | 4.1; unverified, see A12. |
