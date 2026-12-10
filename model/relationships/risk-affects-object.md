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

Consumed by:
- leanix, through `archer-to-leanix-criticality` (wave 3; D8, D12, Delta 1b). The link
  travels with the risk reference: in LeanIX it is the placement of the reference on the
  fact sheet of the affected object, not a separate relation (D12).

Not consumed by Adonis: where a risk sits in a process is not part of this model (D12).
Integration file planned (run 2). See the relationship table in
[matrix.md](../mastership/matrix.md).

## Native representation

| Tool | Native concept | Notes |
|---|---|---|
| archer (master) | Cross-reference from the risk register record to the application, business process, third-party profile and IT asset records | 4.4; unverified, see A4, A14. |
| leanix | Placement of the read-only risk reference field(s) on the affected fact sheet: Application (application), Business Context (business-process), Provider (vendor), Deployment (application-service); read-only. **Open:** field type for n risks per fact sheet pending a design question on D12 (review-1 F1), see [risk](../objects/risk.md) | D12 (Delta 1b). Written only by `archer-to-leanix-criticality` (planned, run 2). Field names to be confirmed (Q3); unverified, see A12, A18, A19. |
