# Team protocol

How the EA modeling team talks. Messages are short headers that announce a state
change and point to a file. The content lives in files, never in messages.

Adapted from Kevin Sookocheff's
[Designing an autonomous development team](https://sookocheff.com/post/ai/designing-an-autonomous-development-team/),
with two additions for EA work: a **human approval gate** on the design and a
**domain question** channel to the tool owners.

## Message format

```text
<MESSAGE TYPE>
Run: <run-id>
<Key>: <value>
...
```

- The first line is exactly one of the types below. Nothing else goes there.
- `Run:` is always present. A run id is `YYYY-MM-DD-<slug>`, e.g. `2026-12-09-vision`.
- Keys point to files (`Design: .team/design.md`) or give counts (`Blocking: 2`).
- At most five lines of free text after the keys. If more is needed, it belongs in a file.
- A message that does not start with a known type is a protocol error. The receiver
  replies `PROTOCOL ERROR` to the sender and does nothing else.

### Sending a message

- **Team mode**: send it with `SendMessage` to the receiver's name
  (`architect`, `modeler`, `reviewer`, or the Lead).
- **Relay mode** (Claude Code on the web and other sessions without `SendMessage`):
  end your turn with each outgoing message in its own fenced block tagged `message`,
  with a `To:` line first. The Lead delivers it. Example:

  ````text
  ```message
  To: reviewer
  REVIEW REQUEST
  Run: 2026-12-09-vision
  Files: model/objects/application.md, model/mastership/matrix.md
  Design steps covered: S1, S2
  ```
  ````

  In relay mode every agent starts fresh, handles one incoming message and stops.
  It knows the run only from files, which is why files hold all state.

## Message types

| Type | From → To | Meaning | Required keys |
|---|---|---|---|
| `PLAN READY` | Architect → Lead | Design is ready for human approval | `Design`, `Waves`, `Open questions` |
| `PLAN APPROVED` | Lead → Architect, Modeler | Georg approved the design (possibly with notes) | `Design`, `Scope` (which wave or `target`), `Approved by` |
| `PLAN REJECTED` | Lead → Architect | Georg wants changes before approval | `Notes` (file or ≤5 lines) |
| `PLAN ACK` | Modeler → Architect | Modeler has read the approved design | `Steps` |
| `DESIGN QUESTION` | Modeler → Architect | Gap or contradiction in the design | `Ref` (section of design.md), question |
| `DESIGN ANSWER` | Architect → Modeler | Gap resolved in design.md | `Ref`, `Approval needed: yes/no` |
| `DOMAIN QUESTION` | Architect or Modeler → Lead | Needs a fact only a human or tool owner knows | `Tool`, `Question`, `Blocking: yes/no` |
| `DOMAIN ANSWER` | Lead → asker | Answer recorded in `.team/domain-log.md` | `Ref` (entry id) |
| `REVIEW REQUEST` | Modeler → Reviewer | Model changes ready for inspection | `Files`, `Design steps covered` |
| `REVIEW FINDINGS` | Reviewer → Modeler | Issues found | `Review`, `Blocking`, `Major`, `Minor`, `Cycle` |
| `FIXES READY` | Modeler → Reviewer | Findings addressed | `Review` (the one being answered), `Files` |
| `VERDICT: APPROVED` | Reviewer → Lead | Work matches the design, no blocking issues | `Review`, `Cycle` |
| `VERDICT: ESCALATE` | Reviewer → Lead | Blocking issues remain after the last cycle, or a dispute the agents cannot settle | `Review`, `Reason` |
| `PROTOCOL ERROR` | anyone → sender | Message was malformed or went to the wrong role | `Expected` |

Both sides of every message type must handle it. If an agent receives a type its
definition does not list, it replies `PROTOCOL ERROR`.

## Topology

```text
                 Georg (approves design, merges PR)
                   ▲            │
                   │            ▼
 tool owners ◄── Lead (coordinator)
                   ▲  │  ▲
     PLAN READY    │  │  │  VERDICT / DOMAIN QUESTION
                   │  │  │
            Architect │  Reviewer
                 ▲ │  │    ▲ │
  DESIGN QUESTION│ │  │    │ │ REVIEW FINDINGS
                 │ ▼  ▼    │ ▼
                  Modeler ─┘
             (REVIEW REQUEST / FIXES READY)
```

Rules:

1. **Reviewer never messages the Architect.** Design concerns go into the review
   as findings. The Modeler decides whether they are real design gaps and, if so,
   sends a `DESIGN QUESTION`.
2. **Architect and Modeler talk directly** for design questions. The Lead is not in that path.
3. **Only the Lead talks to humans.** Agents send `DOMAIN QUESTION` to the Lead,
   who asks Georg or the tool owner and records the answer in `.team/domain-log.md`.
4. **No model work before `PLAN APPROVED`.** The Modeler waits for the Lead, not for `PLAN READY`.
5. **A design answer that changes mastership, the meta model or the wave plan needs
   approval again.** The Architect sets `Approval needed: yes` and also sends a new
   `PLAN READY` to the Lead. The Modeler pauses work touching that section until `PLAN APPROVED`.

## Review loop

- At most **3 review cycles** per run (`review-1` to `review-3`).
- Finding severities: **blocking** (must fix, design not met or model inconsistent),
  **major** (should fix in this run), **minor** (may defer, logged).
- After cycle 3, if blocking findings remain, the Reviewer sends `VERDICT: ESCALATE`.
- The Reviewer may also escalate early when the Modeler and Reviewer disagree on a
  finding twice.

## Escalation

The Lead writes `.team/escalations/escalation-N.md` and brings it to Georg, who
chooses one of:

- **Extend**: one or more extra review cycles.
- **Accept**: merge with the known issues, which are logged as minor follow-ups.
- **Redesign**: back to the Architect with notes (`PLAN REJECTED`).
- **Abandon**: close the run without merging.

## Diagrams

`diagrams/` holds Mermaid pictures of the model (object model, mastership map,
integration map, wave roadmap). They are a **step, not a role**: the script
`tools/generate_diagrams.py` derives them from `model/`, so they can never say
something the model files don't.

- **Who runs it:** the Lead, because only the Lead has a shell (the Modeler and
  Reviewer only read and write files). The Lead runs `python3 tools/generate_diagrams.py`
  each time the Modeler sends `REVIEW REQUEST` or `FIXES READY`, before delivering it,
  and runs `python3 tools/generate_diagrams.py --check` before every commit.
- **Reviewer:** reads `diagrams/` as a visual cross-check of the model. Anything that
  looks wrong is a finding against the **model file** it comes from, never against
  `diagrams/`. A diagram whose content clearly predates the model files is a
  `conventions` finding, so the Lead regenerates.
- **Nobody edits `diagrams/` by hand.** A GitHub check (`.github/workflows/diagrams.yml`)
  fails a pull request whose diagrams don't match the model.

## End of a run

A run ends with `VERDICT: APPROVED` or a human decision on an escalation. The Lead
then regenerates the diagrams, commits, opens a pull request and shuts the team down. Georg reviews and merges.
