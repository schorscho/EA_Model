---
id: control-mitigates-risk
name: Control mitigates risk
kind: relationship
from: control
to: risk
cardinality: "n:m"
master: archer
design_ref: "design.md#d5-relationship-types-and-mastership"
status: target
---

# Control mitigates risk

## Meaning

The control reduces the likelihood or impact of the risk. The control owner sets the
link in Archer (D5). Both ends are mastered in Archer.

Consumed by:
- adonis, through `archer-to-adonis-grc` (wave 3; D8, D12, Delta 1c), read-only. Process
  owners see which control covers which risk when they place controls
  ([control-embedded-in-process](control-embedded-in-process.md)).

Integration file planned (run 2). See the relationship table in
[matrix.md](../mastership/matrix.md).

## Native representation

| Tool | Native concept | Notes |
|---|---|---|
| archer (master) | Cross-reference between control record and risk register record | 4.4; unverified, see A4. |
| adonis | Relation between the control object in the Control Pool and the risk object in the Risk Pool (both consumer pools); read-only | D12 (Delta 1c), 4.5. Written only by `archer-to-adonis-grc` (planned, run 2). Unverified, see A5, A19. |
