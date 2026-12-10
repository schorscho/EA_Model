# Ownership: one writer per file

Every file in this repo has exactly one writer. Everyone else only reads it.
If you need a change in a file you don't own, send a message to its owner.

## Artifacts

| Path | Writer | Readers | Purpose |
|---|---|---|---|
| `.team/design.md` | Architect | all | Vision, scope, target meta model, mastership decisions, wave plan |
| `model/**` | Modeler | all | The information model itself (see `docs/model-conventions.md`) |
| `diagrams/**` | `tools/generate_diagrams.py`, run by the Lead | all | Mermaid pictures of `model/`; generated, never edited by hand |
| `.team/reviews/<run-id>/review-N.md` | Reviewer | all | Findings and verdict for cycle N |
| `.team/status.md` | Lead | all | Current run, phase, last message, open escalations |
| `.team/messages.md` | Lead | all | Log of every protocol message in the run |
| `.team/domain-log.md` | Lead | all | Questions to humans and tool owners, with their answers |
| `.team/escalations/escalation-N.md` | Lead | Georg | Escalations needing a human decision |
| `context/**` | Humans (via PR) | all agents | Current-state material: exports, tool docs, owner notes |
| `docs/**`, `CLAUDE.md`, `README.md`, `.claude/**`, `tools/**`, `.github/**` | Humans (via PR) | all | How the team works. Agents propose changes, they don't make them |

Git commits and pull requests are made by the **Lead** only, so agents never race
on the git index.

## Actors

| Actor | Kind | Responsibilities |
|---|---|---|
| Lead | Claude (the session that runs `/ea-team`) | Starts the team, keeps it moving, runs the approval gate, relays domain questions, handles escalations, regenerates the diagrams, commits and opens PRs |
| Architect | Agent (`.claude/agents/ea-architect.md`) | Researches and writes the design |
| Modeler | Agent (`.claude/agents/ea-modeler.md`) | Writes the model files from the approved design |
| Reviewer | Agent (`.claude/agents/ea-reviewer.md`) | Checks model against design and tool constraints, gives the verdict |
| Georg | Human, EA owner | Approves designs, decides escalations, reviews and merges PRs |
| Tool owners | Humans | Answer domain questions about their tool (see below) |

### Tool owners

Fill in names as they are confirmed. Until then, Georg answers or redirects.

| Tool | Scope in this model | Owner |
|---|---|---|
| SAP LeanIX | EA repository: applications, capabilities, interfaces, tech stack | TBD |
| ServiceNow (ITSM/SPM) | Service management, service portfolio, demand | TBD |
| ServiceNow CMDB | Configuration items and operational relationships (CSDM) | TBD |
| RSA Archer | Governance, risk, compliance, third-party risk | TBD |
| BOC Adonis | Business process models | TBD |
| Clarity PPM | Portfolio, projects, investments, resources | TBD |
