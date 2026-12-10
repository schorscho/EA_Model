---
id: initiative
name: Initiative
kind: object
master: clarity
consumers: [leanix, archer]
identifier: global initiative id (the Clarity investment id)
design_ref: "design.md#d4-object-types-and-mastership"
status: target
---

# Initiative

## Definition

A time-bound change effort with its own budget: program or project (the ArchiMate work
package). Lifecycle, budget and status live in Clarity (D4).

## Global key

- `identifier`: the global initiative id. **Clarity issues it** as the investment id
  (D1.5). No other tool creates initiatives (D2).
- Consumers store the global id in a read-only field:

| Consumer | Field that holds the global id |
|---|---|
| leanix | to be confirmed, Q3 (external id on the Initiative fact sheet) |
| archer | to be confirmed, Q3 (A14) |

## Key attributes

| Attribute | Type | Master | Notes |
|---|---|---|---|
| Global initiative id | id | clarity | See "Global key". |
| Name | text | clarity | |
| Type | enum (program, project) | clarity | LeanIX keeps two to three aggregated levels only (4.1). |
| Parent initiative | reference (initiative) | clarity | Clarity hierarchy. |
| Status and phase | enum | clarity | Consumers mirror it; deletes are never propagated (D7). |
| Start and end dates | dates | clarity | |
| Investment financials (budget, cost) | money | clarity | Stay in Clarity; not replicated (D1.6). |

## Lifecycle

Created from a demand (`demand`, planned (run 2)) and managed in Clarity. LeanIX shows
an aggregated copy for roadmaps and records the architecture impact through
[initiative-affects-application](../relationships/initiative-affects-application.md),
which Clarity consumes. Archer uses the initiative for project risk scope.

## Native representation

| Tool | Native concept | Notes |
|---|---|---|
| clarity (master) | Investment of type Project (Program is a project in a hierarchy) | 4.6; unverified, see A6. |
| leanix | Initiative fact sheet (aggregated: Program, Project) | 4.1; unverified, see A12. |
| archer | Record used for project risk scope | Record type unverified, see A14, Q3. |

## Relationships

- [initiative-affects-application](../relationships/initiative-affects-application.md)
- planned (run 2): initiative-contributes-to-objective, initiative-in-portfolio
