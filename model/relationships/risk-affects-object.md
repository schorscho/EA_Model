---
id: risk-affects-object
name: Risk affects object
kind: relationship
from: risk
to: [application, business-process, vendor, application-service]
cardinality: "n:m"
master: archer
design_ref: "design.md#d5-relationship-types-and-mastership"
status: target
---

# Risk affects object

## Meaning

The risk threatens the application, business process, vendor or application service.
The risk owner sets the link in Archer (D5), against Archer's read-only consumer copies
of the target objects (fed in W3).

Consumed by: none. D8 lists no flow that carries this relationship. LeanIX receives
risk references through `archer-to-leanix-criticality` (D8); whether this link travels
with them is raised as a design question in this run. See the relationship table in
[matrix.md](../mastership/matrix.md).

## Native representation

| Tool | Native concept | Notes |
|---|---|---|
| archer (master) | Cross-reference from the risk register record to the application, business process, third-party profile and IT asset records | 4.4; unverified, see A4, A14. |
