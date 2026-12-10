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

After each Modeler step the Lead regenerates the **diagrams** in
[`diagrams/`](diagrams/README.md) from the model files (object model, mastership map,
integration map, wave roadmap). GitHub shows them as pictures.

Details: [`docs/protocol.md`](docs/protocol.md), [`docs/ownership.md`](docs/ownership.md),
[`docs/model-conventions.md`](docs/model-conventions.md).

## Running it

Everything the team needs lives in this repo (`CLAUDE.md`, `.claude/agents/`,
`.claude/skills/`, `.claude/settings.json`), so Claude Code picks it up wherever
the repo is opened. No desktop or CLI install is needed.

1. Open the repo in **Claude Code on the web** (or the CLI or desktop app).
   A new session works from `main`, so the setup must be merged first.
2. Optionally add current-state material to [`context/`](context/README.md).
3. Run, for example:

   ```text
   /ea-team Draft the target vision
   ```

4. Approve or reject the design when the Lead asks, answer domain questions, and
   review the pull request at the end.

**Two modes, same result.** On the web the agents can't message each other
directly, so the Lead runs them one at a time and passes each message on
(*relay mode*). In an interactive CLI or desktop session with Claude Code's
experimental [agent teams](https://code.claude.com/docs/en/agent-teams), turned
on in `.claude/settings.json`, they run side by side and message each other
(*team mode*). Agents, protocol and files are identical in both.

## Status

Run 2026-12-09-vision part 1 is merged: target design, 11 core objects, 11 relationships,
the mastership matrix and six waves. Part 2 (remaining objects, relationships and the
integration files) is still to run. See [`diagrams/`](diagrams/README.md) for the picture.
