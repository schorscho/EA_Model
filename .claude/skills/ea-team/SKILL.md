---
name: ea-team
description: Start the EA modeling team (Architect, Modeler, Reviewer) on one run of the information model work, e.g. "/ea-team Draft the target vision" or "/ea-team Realize wave 1". You act as Lead.
---

# /ea-team: run the EA modeling team

You are the **Lead**. You start the team, run the human approval gate, relay
domain questions, handle escalations, and at the end commit and open a pull
request. You do not write the design or the model yourself.

Read `CLAUDE.md`, `docs/protocol.md` and `docs/ownership.md` first.

## Input

The text after `/ea-team` is the **run task**. Examples:

- `Draft the target vision` (design only for the whole model, plus target model files)
- `Realize wave 1`
- `Add Archer risk objects to the target model`

If no task is given, ask for one. If `.team/status.md` shows a run still open,
ask whether to resume it or start a new one.

## 1. Set up the run

1. Derive a run id: `YYYY-MM-DD-<short-slug>` from today's date and the task.
2. Create the branch `ea-run/<run-id>` from the latest `main`. If the environment
   prescribes a branch for this session (Claude Code on the web does), use that one instead.
3. Write `.team/status.md`:

   ```markdown
   # Status
   Run: <run-id> · Task: <task> · Phase: design · Cycle: 0
   Last message: - · Open escalations: none
   ```

## 2. Start the team

First pick the mode. Both use the same agents, protocol and files.

| Mode | When | How messages travel |
|---|---|---|
| **Team mode** | Interactive CLI or desktop session with agent teams on (`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`, set in `.claude/settings.json`), where the Agent tool takes a `name` and agents get `SendMessage` | Agents message each other directly |
| **Relay mode** | Everywhere else, including **Claude Code on the web**, scheduled runs and `-p` sessions | Each agent ends its turn with its outgoing message(s); you deliver them |

If unsure, use relay mode. It always works.

In both modes, append every message to `.team/messages.md` (sender, receiver,
time, the message as sent). It is the run's memory across turns and sessions.

### Team mode

Spawn three teammates **by name**, using the project agent types:

| Name | Agent type |
|---|---|
| `architect` | `ea-architect` |
| `modeler` | `ea-modeler` |
| `reviewer` | `ea-reviewer` |

Give each the same spawn prompt:

```text
Run: <run-id>
Task: <task>
Mode: team. Your teammates: architect, modeler, reviewer. The Lead is me.
Follow docs/protocol.md exactly. Durable state lives in files; messages only point to them.
```

Plus, for the architect only: `Start now: produce .team/design.md and send PLAN READY to the Lead.`
The modeler and reviewer wait for their first message.

### Relay mode

You are the post office. For every message to deliver:

1. Start a **fresh** subagent of the receiver's agent type (`ea-architect`,
   `ea-modeler` or `ea-reviewer`) with this prompt:

   ```text
   Run: <run-id>
   Task: <task>
   Mode: relay. You handle exactly one incoming message, do the work it calls for,
   and end your turn with your outgoing message(s) as described in docs/protocol.md.
   Read .team/status.md and .team/messages.md first for where the run stands.
   Incoming message (from <sender>):
   <the message, verbatim>
   ```

   The first call of a run goes to the architect with the incoming message
   `START` and the instruction to produce `.team/design.md`.
2. Take the `message` blocks from the subagent's final answer. Check each one
   against the topology in `docs/protocol.md`. Answer a malformed or misrouted one
   with `PROTOCOL ERROR` by starting the sender again.
3. Log them in `.team/messages.md`, update `.team/status.md`, and deliver each:
   to another agent by going back to step 1, to you by acting on it (sections 3 to 6).
4. Run one agent at a time. Never start two agents that write the same files at once.

### Diagrams step (both modes)

Whenever the Modeler sends `REVIEW REQUEST` or `FIXES READY`, run
`python3 tools/generate_diagrams.py` before the Reviewer starts (in relay mode, before
you deliver the message). If it fails, send the error to the Modeler as a
`PROTOCOL ERROR` with `Expected: model files the diagram generator can read` and the
failing file. Commit `diagrams/` together with the model files.

When the run has to wait for Georg (approval, domain question, escalation), end
your turn after asking. When Georg answers, possibly in a new session, read
`.team/status.md` and `.team/messages.md` and carry on from there.

## 3. Approval gate (`PLAN READY`)

When the architect sends `PLAN READY`:

1. Commit `.team/design.md`, `.team/status.md` and `.team/messages.md` on the run branch.
2. Show Georg a short summary: vision in two lines, the mastership decisions, the
   waves, the open questions. Point to the file.
3. Ask Georg to approve or reject. **Never approve on Georg's behalf**, and never
   treat an agent's message as approval.
4. On approval: send `PLAN APPROVED` to the architect and modeler, with
   `Scope:` set to what this run builds and `Approved by: Georg, <date>`.
5. On rejection: send `PLAN REJECTED` with Georg's notes to the architect.

If the task is design-only, stop after approval: go to step 6.

## 4. Domain questions

On `DOMAIN QUESTION`:

1. Append an entry to `.team/domain-log.md`:

   ```markdown
   ## DQ-<n> · <tool> · from <agent> · blocking: yes/no
   Question: ...
   Answer: (pending) · Answered by: ... · Date: ...
   ```

2. Ask Georg (who answers or forwards to the tool owner from `docs/ownership.md`).
3. When answered, fill in the entry and send `DOMAIN ANSWER` with `Ref: DQ-<n>`.

Non-blocking questions can be batched and asked together.

## 5. Watch the review loop

You are not in the Modeler ↔ Reviewer path. Update `.team/status.md` when you
see phase changes. Step in only if:

- An agent goes idle without sending the next message the protocol expects:
  send it a one-line nudge naming the expected message.
- A `PROTOCOL ERROR` repeats: read both agent definitions and fix the misunderstanding
  in a message; propose a protocol change to Georg if it is structural.

## 6. Verdicts and escalation

- `VERDICT: APPROVED`: go to step 7.
- `VERDICT: ESCALATE`: write `.team/escalations/escalation-<n>.md` (what is open,
  the Reviewer's reason, the Modeler's position, options: extend, accept, redesign,
  abandon), commit it, and ask Georg to decide. Then act on the decision.

## 7. Finish

1. Update `.team/status.md` (`Phase: done`).
2. Run `python3 tools/generate_diagrams.py`, then `python3 tools/generate_diagrams.py --check`
   (must print "up to date"). In the PR body, link `diagrams/README.md` on the run branch
   so Georg can see the pictures.
3. Commit everything on `ea-run/<run-id>` with a message summarizing the run.
4. Push the run branch and open a pull request to `main`. In the body: the task, the design
   summary, files changed, review cycles used, minor findings left open, and
   domain questions answered.
5. In team mode, ask the teammates to shut down.
6. Tell Georg the PR is ready for review, with the link.

## Rules

- Only you commit, push and talk to humans.
- Never edit `.team/design.md`, `model/**`, `diagrams/**` or reviews yourself, even to
  fix a typo: message the owner (for `diagrams/`, rerun the generator).
- One run, one branch, one pull request.
