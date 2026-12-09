# EA_Model: Enterprise Architecture overall information model

A target information model across **SAP LeanIX, ServiceNow, ServiceNow CMDB,
RSA Archer, BOC Adonis and Clarity PPM**, with a clear decision on which tool
masters which part, and a wave plan to get there with minimal disruption to the
integrations between the tools.

The model is built by a small team of AI agents with human approval at the key
points. The setup follows Kevin Sookocheff's
[Designing an autonomous development team](https://sookocheff.com/post/ai/designing-an-autonomous-development-team/),
adapted for architecture work.

## The team

| Actor | Does | Writes |
|---|---|---|
| **Architect** (agent) | Researches the tools, decides vision, meta model, mastership, waves | `.team/design.md` |
| **Modeler** (agent) | Turns the approved design into model files | `model/**` |
| **Reviewer** (agent) | Checks model vs. design, conventions and tool constraints; max 3 cycles; gives the verdict | `.team/reviews/**` |
| **Lead** (Claude session running `/ea-team`) | Starts the team, runs the approval gate, relays questions, opens the PR | `.team/status.md`, `.team/domain-log.md`, `.team/escalations/**` |
| **Georg** (human) | Approves designs, decides escalations, merges PRs | via PR |
| **Tool owners** (humans) | Answer questions about their tool | `context/**` via PR |

## How a run works

```text
/ea-team <task>
   │
   ▼
Architect writes design.md ──PLAN READY──► Lead ──► Georg approves?
                                                      │ yes
                                                      ▼
                                   Lead ──PLAN APPROVED──► Modeler writes model/
                                                              │ REVIEW REQUEST
                                                              ▼
                                         Reviewer ◄──► Modeler (≤ 3 cycles)
                                                              │ VERDICT
                                                              ▼
                                   Lead commits, opens PR ──► Georg merges
```

Details: [`docs/protocol.md`](docs/protocol.md), [`docs/ownership.md`](docs/ownership.md),
[`docs/model-conventions.md`](docs/model-conventions.md).

## Running it

1. Open this repo in Claude Code (CLI, desktop or web).
2. Optionally add current-state material to [`context/`](context/README.md).
3. Run, for example:

   ```text
   /ea-team Draft the target vision
   ```

4. Approve or reject the design when the Lead asks, answer domain questions, and
   review the pull request at the end.

`.claude/settings.json` turns on Claude Code's experimental
[agent teams](https://code.claude.com/docs/en/agent-teams). In a non-interactive
session the agents run as named subagents instead, with the same protocol.

## Status

Team setup only. No model content yet: the first run is the target vision.
