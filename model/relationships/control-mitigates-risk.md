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

Consumed by: none. D8 lists no flow that carries this relationship, although Adonis
consumes both risk and control through `archer-to-adonis-grc`; this is raised as a
design question in this run. See the relationship table in
[matrix.md](../mastership/matrix.md).

## Native representation

| Tool | Native concept | Notes |
|---|---|---|
| archer (master) | Cross-reference between control record and risk register record | 4.4; unverified, see A4. |
