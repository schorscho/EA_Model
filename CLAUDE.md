# EA_Model

This repo holds the **Enterprise Architecture overall information model** that spans
SAP LeanIX, ServiceNow, ServiceNow CMDB, RSA Archer, BOC Adonis and Clarity PPM,
and decides which tool masters which part of it. The work starts with a target
vision and is realized in waves that keep disruption to the tool integrations minimal.

The work is done by an agent team. Start a run with `/ea-team <task>`.

## Read first

- `docs/protocol.md`: message types, who talks to whom, review loop, escalation.
- `docs/ownership.md`: who writes which file, actors and tool owners.
- `docs/model-conventions.md`: layout and format of `model/`.

## Hard rules

1. **Single writer.** Only touch the files your role owns (`docs/ownership.md`).
   To change anything else, message its owner.
2. **Files hold state, messages point to files.** Keep messages to the protocol format.
3. **No model work without an approved design.** Georg approves every design
   before the Modeler starts. Agents never approve on a human's behalf.
4. **Ask, don't guess, on tool facts.** Facts about how a specific tool is
   configured here (custom fact sheet types, CMDB classes, Archer apps, integrations
   in place) come from `context/` or a `DOMAIN QUESTION`, never from assumption.
5. **Only the Lead commits and opens pull requests.** Georg merges.
6. **Diagrams are generated, never edited.** The Lead runs
   `python3 tools/generate_diagrams.py` whenever `model/` changed (see `docs/protocol.md`,
   "Diagrams"). A wrong diagram means a wrong model file: fix the model file.

## Repo layout

```text
.claude/agents/     ea-architect, ea-modeler, ea-reviewer
.claude/skills/     ea-team (the Lead's playbook)
.team/              run state: design.md, status.md, messages.md, domain-log.md, reviews/, escalations/
model/              the information model (target state + waves)
diagrams/           Mermaid diagrams generated from model/ (never edit by hand)
tools/              generate_diagrams.py
context/            current-state input from humans
docs/               protocol, ownership, conventions
```
