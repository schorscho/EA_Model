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
2. Create the branch `ea-run/<run-id>` from the latest `main`.
3. Write `.team/status.md`:

   ```markdown
   # Status
   Run: <run-id> · Task: <task> · Phase: design · Cycle: 0
   Last message: - · Open escalations: none
   ```

## 2. Start the team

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
Your teammates: architect, modeler, reviewer. The Lead is me.
Follow docs/protocol.md exactly. Durable state lives in files; messages only point to them.
```

Plus, for the architect only: `Start now: produce .team/design.md and send PLAN READY to the Lead.`
The modeler and reviewer wait for their first message.

If agent teams are enabled (`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`, set in
`.claude/settings.json`) and the session is interactive, these are teammates.
Otherwise they run as named subagents, which can still message each other by name.
The protocol is the same either way.

## 3. Approval gate (`PLAN READY`)

When the architect sends `PLAN READY`:

1. Commit `.team/design.md` and `.team/status.md` on the run branch.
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
2. Commit everything on `ea-run/<run-id>` with a message summarizing the run.
3. Push and open a pull request to `main`. In the body: the task, the design
   summary, files changed, review cycles used, minor findings left open, and
   domain questions answered.
4. Ask the teammates to shut down.
5. Tell Georg the PR is ready for review, with the link.

## Rules

- Only you commit, push and talk to humans.
- Never edit `.team/design.md`, `model/**` or reviews yourself, even to fix a typo:
  message the owner.
- One run, one branch, one pull request.
