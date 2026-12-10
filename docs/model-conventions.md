# Model conventions

How the model files under `model/` are laid out and written. The Modeler follows
these, the Reviewer checks them. Change them by pull request, not inside a run.

## Layout

```text
model/
├── objects/        one file per object type, e.g. application.md, business-capability.md
├── relationships/  one file per relationship type, e.g. application-supports-capability.md
├── mastership/
│   └── matrix.md   object (and key attribute) × tool: who masters, who consumes
├── integrations/   one file per integration flow between two tools
└── waves/          one file per wave: the transition from today to the next state
```

`model/` describes the **target** state. `model/waves/` describes how to get there
step by step. The **current** state is input material in `context/`.

## File format

Each file starts with YAML front matter, then Markdown.

### Object type (`model/objects/<id>.md`)

```yaml
---
id: application            # kebab-case, unique, matches file name
name: Application
kind: object
master: leanix             # exactly one of the tool ids below
consumers: [servicenow-cmdb, archer, clarity]
identifier: <which attribute is the cross-tool key>
design_ref: "design.md#..."  # section that motivates it
status: target             # target | transitional | retired
---
```

Body: definition, key attributes table (attribute, type, master, notes), lifecycle,
native representation in each tool (e.g. LeanIX fact sheet type, CSDM class).

### Relationship type (`model/relationships/<id>.md`)

Front matter: `id`, `name`, `kind: relationship`, `from`, `to`, `cardinality`,
`master`, `design_ref`, `status`. Body: meaning and native representation per tool.

### Integration flow (`model/integrations/<id>.md`)

Front matter: `id`, `kind: integration`, `source`, `target`, `objects` (list of
object ids), `direction` (`push` / `pull` / `bidirectional`), `trigger`
(`event` / `scheduled` / `manual`), `status` (`existing` / `changed` / `new` / `retired`),
`wave`. Body: field mapping, conflict rule, what breaks if it stops.

### Wave (`model/waves/wave-N.md`)

Front matter: `id`, `kind: wave`, `design_ref`, `depends_on`. Body: what changes,
which integrations change (by id), cut-over and fallback, disruption assessment.

## Tool ids

`leanix`, `servicenow`, `servicenow-cmdb`, `archer`, `adonis`, `clarity`.

## What the diagram generator reads

`tools/generate_diagrams.py` draws `diagrams/` from these files, so keep their shape:

- Front matter of every object, relationship, integration and wave file (fields above).
- In `model/mastership/matrix.md`: the tables under the headings starting with
  `1. Object types` and `3. Relationship types`, with the tool columns in the order of
  the tool ids below. A row whose first cell says `planned` and has no file yet is drawn dashed.
- In each wave file: the table under the `Integrations` heading, rows
  `| introduced | \`<integration-id>\` ... |`. Until a flow has a file in
  `model/integrations/`, its source and target are read from its id
  (`<source>-to-<target>-<topic>`), so name flows that way.

## Rules the Reviewer enforces

1. Every object and relationship has exactly one `master`.
2. Every consumer of an object is fed by an integration flow (or marked manual, with reason).
3. Every `from`, `to`, `objects` and `depends_on` reference resolves to an existing file.
4. Every file has a `design_ref` that exists in `.team/design.md`.
5. No wave leaves a consumer without a source: an integration is retired only in
   the same wave or after its replacement goes live.
6. Names follow the tool's native vocabulary in the "native representation" section,
   and a neutral, tool-independent name in `name`.
