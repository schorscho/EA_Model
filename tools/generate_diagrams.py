#!/usr/bin/env python3
"""Generate the Mermaid diagrams in diagrams/ from the model files in model/.

Usage (from the repository root):

    python3 tools/generate_diagrams.py          # write diagrams/*.md
    python3 tools/generate_diagrams.py --check  # exit 1 if diagrams/ is out of date

The diagrams are generated output: never edit diagrams/ by hand. Change the
model files and run this script again. Output is deterministic (sorted, no
timestamps), so "--check" can compare it byte for byte.

Sources, in order of authority:

1. Front matter of model/objects/*.md, model/relationships/*.md,
   model/integrations/*.md and model/waves/*.md.
2. model/mastership/matrix.md, for objects and relationships that are listed
   there but have no file yet ("planned"). They are drawn dashed.
3. The "Integrations" table of each wave file, for integration flows that have
   no file in model/integrations/ yet. Their source and target tool are read
   from the flow id (<source>-to-<target>-<topic>).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML is missing: run `pip install pyyaml` first.")

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
OUT = ROOT / "diagrams"

TOOLS = ["leanix", "servicenow", "servicenow-cmdb", "archer", "adonis", "clarity"]
TOOL_NAMES = {
    "leanix": "SAP LeanIX",
    "servicenow": "ServiceNow",
    "servicenow-cmdb": "ServiceNow CMDB",
    "archer": "RSA Archer",
    "adonis": "BOC Adonis",
    "clarity": "Clarity PPM",
}
# Fill and stroke per tool; chosen to stay readable in GitHub's light and dark themes.
TOOL_STYLE = {
    "leanix": ("#dbeafe", "#1d4ed8"),
    "servicenow": ("#dcfce7", "#15803d"),
    "servicenow-cmdb": ("#ccfbf1", "#0f766e"),
    "archer": ("#fee2e2", "#b91c1c"),
    "adonis": ("#fef3c7", "#b45309"),
    "clarity": ("#ede9fe", "#6d28d9"),
}

HEADER = (
    "<!-- GENERATED FILE: do not edit. Source: model/. "
    "Regenerate with `python3 tools/generate_diagrams.py`. -->\n"
)


# --------------------------------------------------------------------------
# Reading the model
# --------------------------------------------------------------------------

def front_matter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        return {}
    return yaml.safe_load(m.group(1)) or {}


def body(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    return re.sub(r"^---\s*\n.*?\n---\s*\n", "", text, count=1, flags=re.S)


def as_list(value) -> list:
    if value is None:
        return []
    if isinstance(value, list):
        return [str(v) for v in value]
    return [str(value)]


def load_dir(sub: str) -> dict[str, dict]:
    items = {}
    folder = MODEL / sub
    if not folder.is_dir():
        return items
    for path in sorted(folder.glob("*.md")):
        fm = front_matter(path)
        if not fm.get("id"):
            continue
        fm["_file"] = path.relative_to(ROOT).as_posix()
        items[str(fm["id"])] = fm
    return items


def split_row(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def table_rows(text: str, heading_prefix: str) -> list[list[str]]:
    """Data rows of the first table under the heading that starts with heading_prefix."""
    rows, in_section, seen_sep = [], False, False
    for line in text.splitlines():
        if line.startswith("#"):
            if in_section and rows:
                break
            in_section = line.lstrip("# ").startswith(heading_prefix)
            seen_sep = False
            continue
        if not in_section or not line.startswith("|"):
            continue
        if re.match(r"^\|\s*-", line):
            seen_sep = True
            continue
        if seen_sep:
            rows.append(split_row(line))
    return rows


def first_cell_id(cell: str) -> tuple[str, bool]:
    """Id and planned flag from a matrix first cell ('[id](..) planned (run 2)' or 'id, planned')."""
    m = re.search(r"\[([a-z0-9-]+)\]", cell)
    ident = m.group(1) if m else re.match(r"([a-z0-9-]+)", cell).group(1)
    return ident, "planned" in cell


def ends(text: str) -> list[str]:
    text = re.sub(r"\(.*?\)", "", text)
    return [t.strip() for t in text.split("/") if t.strip()]


def tool_of_flow(flow_id: str) -> tuple[str | None, str | None]:
    m = re.match(r"^(.*?)-to-(.*)$", flow_id)
    if not m:
        return None, None
    src = m.group(1) if m.group(1) in TOOLS else None
    rest = m.group(2)
    tgt = None
    for tool in sorted(TOOLS, key=len, reverse=True):
        if rest == tool or rest.startswith(tool + "-"):
            tgt = tool
            break
    return src, tgt


class Model:
    def __init__(self) -> None:
        self.objects = load_dir("objects")
        self.relationships = load_dir("relationships")
        self.integrations = load_dir("integrations")
        self.waves = load_dir("waves")
        self.planned_objects: dict[str, dict] = {}
        self.planned_relationships: dict[str, dict] = {}
        self.flows: dict[str, dict] = {}
        self._read_matrix()
        self._read_flows()

    def _read_matrix(self) -> None:
        path = MODEL / "mastership" / "matrix.md"
        if not path.exists():
            return
        text = body(path)
        for row in table_rows(text, "1. Object types"):
            ident, planned = first_cell_id(row[0])
            if ident in self.objects or not planned:
                continue
            marks = dict(zip(TOOLS, row[1:7]))
            master = next((t for t, v in marks.items() if v == "M"), None)
            consumers = [t for t, v in marks.items() if v == "C"]
            self.planned_objects[ident] = {"id": ident, "master": master, "consumers": consumers}
        for row in table_rows(text, "3. Relationship types"):
            ident, planned = first_cell_id(row[0])
            if ident in self.relationships or not planned or "→" not in row[1]:
                continue
            frm, to = row[1].split("→", 1)
            marks = dict(zip(TOOLS, row[3:9]))
            master = next((t for t, v in marks.items() if v == "M"), None)
            self.planned_relationships[ident] = {
                "id": ident,
                "name": ident.replace("-", " "),
                "from": ends(frm),
                "to": ends(to),
                "cardinality": re.sub(r"\s*\(.*\)", "", row[2]),
                "master": master,
            }

    def _read_flows(self) -> None:
        for ident, fm in self.integrations.items():
            self.flows[ident] = {
                "id": ident,
                "source": fm.get("source"),
                "target": fm.get("target"),
                "wave": str(fm.get("wave", "")),
                "planned": False,
            }
        for wave_id, fm in self.waves.items():
            rows = table_rows(body(MODEL / "waves" / f"{wave_id}.md"), "Integrations")
            for row in rows:
                if len(row) < 2 or row[0] != "introduced":
                    continue
                m = re.search(r"`([a-z0-9-]+)`", row[1])
                if not m:
                    continue
                ident = m.group(1)
                flow = self.flows.setdefault(ident, {"id": ident, "planned": True})
                if not flow.get("wave"):
                    flow["wave"] = wave_id
                if not flow.get("source"):
                    flow["source"], flow["target"] = tool_of_flow(ident)

    def all_objects(self) -> dict[str, dict]:
        merged = {}
        for ident, fm in self.objects.items():
            merged[ident] = {
                "id": ident,
                "name": fm.get("name", ident),
                "master": fm.get("master"),
                "consumers": as_list(fm.get("consumers")),
                "planned": False,
            }
        for ident, fm in self.planned_objects.items():
            merged[ident] = {**fm, "name": ident.replace("-", " ").capitalize(), "planned": True}
        return dict(sorted(merged.items()))

    def all_relationships(self) -> dict[str, dict]:
        merged = {}
        for ident, fm in self.relationships.items():
            merged[ident] = {
                "id": ident,
                "name": fm.get("name", ident),
                "from": as_list(fm.get("from")),
                "to": as_list(fm.get("to")),
                "cardinality": str(fm.get("cardinality", "")),
                "master": fm.get("master"),
                "planned": False,
            }
        for ident, fm in self.planned_relationships.items():
            merged[ident] = {**fm, "planned": True}
        return dict(sorted(merged.items()))


# --------------------------------------------------------------------------
# Mermaid helpers
# --------------------------------------------------------------------------

def nid(ident: str) -> str:
    return "n_" + re.sub(r"[^a-zA-Z0-9]", "_", ident)


def label(text: str) -> str:
    return '"' + str(text).replace('"', "'") + '"'


def class_defs() -> list[str]:
    lines = []
    for tool in TOOLS:
        fill, stroke = TOOL_STYLE[tool]
        lines.append(f"  classDef {nid(tool)} fill:{fill},stroke:{stroke},color:#111827")
        lines.append(
            f"  classDef {nid(tool)}_planned fill:{fill},stroke:{stroke},"
            f"color:#111827,stroke-dasharray:5 4"
        )
    return lines


def legend() -> str:
    return "Colour = master tool: " + ", ".join(
        f"{TOOL_NAMES[t]} ({TOOL_STYLE[t][1]})" for t in TOOLS
    ) + "."


def wave_label(wave: str) -> str:
    m = re.match(r"wave-(\d+)$", wave or "")
    return f"W{m.group(1)}" if m else (wave or "?")


def page(title: str, intro: list[str], blocks: list[tuple[str, list[str]]], extra: list[str] = ()) -> str:
    out = [HEADER, f"# {title}", ""]
    out += intro
    for heading, mermaid in blocks:
        if heading:
            out += ["", f"## {heading}"]
        out += ["", "```mermaid", *mermaid, "```"]
    if extra:
        out += ["", *extra]
    return "\n".join(out).rstrip() + "\n"


# --------------------------------------------------------------------------
# Diagrams
# --------------------------------------------------------------------------

def short_label(r: dict) -> str:
    """Verb phrase of a relationship id, e.g. application-supports-capability -> supports."""
    tokens = r["id"].split("-")
    src = {t for f in r["from"] for t in f.split("-")}
    dst = {t for t in "-".join(r["to"]).split("-")}

    def matches(token: str, words: set[str]) -> bool:
        if len(token) < 3:  # "in", "by", "on" are verbs' prepositions, not object names
            return token in words
        return any(w.startswith(token) or token.startswith(w) for w in words)

    while len(tokens) > 1 and matches(tokens[0], src):
        tokens.pop(0)
    while len(tokens) > 1 and matches(tokens[-1], dst):
        tokens.pop()
    card = re.sub(r"\s*\(.*\)", "", r["cardinality"])
    return f"{' '.join(tokens)} {card}".strip()


def object_model(model: Model) -> str:
    objects = model.all_objects()
    rels = model.all_relationships()
    lines = ["flowchart LR"]
    for o in objects.values():
        name = o["name"] + (" (planned)" if o["planned"] else "")
        cls = nid(o["master"] or "leanix") + ("_planned" if o["planned"] else "")
        lines.append(f"  {nid(o['id'])}[{label(name)}]:::{cls}")
    for r in rels.values():
        text = short_label(r)
        arrow = f"-. {label(text)} .->" if r["planned"] else f"-- {label(text)} -->"
        for f in r["from"]:
            for t in r["to"]:
                for end in (f, t):
                    if end not in objects:
                        lines.append(f"  {nid(end)}[{label(end + ' (no file)')}]")
                        objects[end] = {"id": end}
                lines.append(f"  {nid(f)} {arrow} {nid(t)}")
    lines += class_defs()
    intro = [
        "Every object type in the target model and the relationship types between them.",
        "Solid boxes and lines have a model file; dashed ones are listed in",
        "[matrix.md](../model/mastership/matrix.md) but not modelled yet.",
        "",
        legend(),
    ]
    rows = ["| Relationship | From → to | Cardinality | Master | File |", "|---|---|---|---|---|"]
    for r in rels.values():
        f = f"[{r['id']}](../model/relationships/{r['id']}.md)" if not r["planned"] else "planned"
        rows.append(
            f"| {r['name']} | {' / '.join(r['from'])} → {' / '.join(r['to'])} | "
            f"{r['cardinality']} | {r['master']} | {f} |"
        )
    return page("Object model", intro, [("", lines)], ["## Relationships", "", *rows])


def mastership(model: Model) -> str:
    objects = model.all_objects()
    lines = ["flowchart TB"]
    # Mermaid lays out unconnected subgraphs right to left, so reverse to read left to right.
    for tool in reversed(TOOLS):
        mastered = [o for o in objects.values() if o.get("master") == tool]
        lines.append(f"  subgraph {nid(tool)}_box[{label(TOOL_NAMES[tool] + ' masters')}]")
        lines.append("    direction LR")
        if not mastered:
            lines.append(f"    {nid(tool)}_none[{label('nothing')}]")
        for o in mastered:
            name = o["name"] + (" (planned)" if o["planned"] else "")
            cls = nid(tool) + ("_planned" if o["planned"] else "")
            lines.append(f"    {nid(o['id'])}[{label(name)}]:::{cls}")
        lines.append("  end")
        lines.append(f"  style {nid(tool)}_box fill:none,stroke:{TOOL_STYLE[tool][1]}")
    lines += class_defs()

    intro = [
        "Which tool masters each object type (the single source of truth for it).",
        "Dashed boxes are planned objects from [matrix.md](../model/mastership/matrix.md).",
        "Attribute exceptions (E1 to E3) are in the matrix, not in this picture.",
    ]
    rows = ["| Object | " + " | ".join(TOOL_NAMES[t] for t in TOOLS) + " |",
            "|---|" + "---|" * len(TOOLS)]
    for o in objects.values():
        cells = []
        for t in TOOLS:
            cells.append("**M**" if o.get("master") == t else ("C" if t in o.get("consumers", []) else ""))
        name = o["name"] + (" (planned)" if o["planned"] else "")
        rows.append(f"| {name} | " + " | ".join(cells) + " |")
    extra = ["## Matrix", "", "**M** = master, C = consumer.", "", *rows]
    return page("Mastership map", intro, [("", lines)], extra)


def integration_map(model: Model) -> str:
    lines = ["flowchart LR"]
    for tool in TOOLS:
        lines.append(f"  {nid(tool)}([{label(TOOL_NAMES[tool])}]):::{nid(tool)}")
    edges: dict[tuple[str, str], list[dict]] = {}
    unknown = []
    for flow in sorted(model.flows.values(), key=lambda f: (f.get("wave", ""), f["id"])):
        if flow.get("source") in TOOLS and flow.get("target") in TOOLS:
            edges.setdefault((flow["source"], flow["target"]), []).append(flow)
        else:
            unknown.append(flow["id"])
    for (src, tgt), flows in sorted(edges.items()):
        text = ", ".join(sorted({wave_label(f.get("wave")) for f in flows}))
        planned = all(f.get("planned") for f in flows)
        arrow = f"-. {label(text)} .->" if planned else f"-- {label(text)} -->"
        lines.append(f"  {nid(src)} {arrow} {nid(tgt)}")
    lines += class_defs()
    intro = [
        "Integration flows between the tools in the target state. An arrow points from",
        "the master to the consumer; its label is the wave that introduces the flow.",
        "Dashed arrows are flows named in the wave plan that have no file in",
        "`model/integrations/` yet.",
    ]
    rows = ["| Flow | From | To | Wave | File |", "|---|---|---|---|---|"]
    for flow in sorted(model.flows.values(), key=lambda f: (f.get("wave", ""), f["id"])):
        f = f"[file](../model/integrations/{flow['id']}.md)" if not flow.get("planned") else "planned"
        rows.append(
            f"| `{flow['id']}` | {TOOL_NAMES.get(flow.get('source'), '?')} | "
            f"{TOOL_NAMES.get(flow.get('target'), '?')} | {wave_label(flow.get('wave'))} | {f} |"
        )
    extra = ["## Flows", "", *rows]
    if unknown:
        extra += ["", "Not drawn (source or target tool unknown): " + ", ".join(f"`{u}`" for u in unknown)]
    return page("Integration map", intro, [("", lines)], extra)


def wave_roadmap(model: Model) -> str:
    lines = ["flowchart LR"]
    for wave_id, fm in model.waves.items():
        lines.append(f"  {nid(wave_id)}[{label(wave_label(wave_id) + ': ' + str(fm.get('name', wave_id)))}]")
    for wave_id, fm in model.waves.items():
        for dep in as_list(fm.get("depends_on")):
            lines.append(f"  {nid(dep)} --> {nid(wave_id)}")
    intro = [
        "The waves from today to the target state. An arrow means \"must be done before\"",
        "(the `depends_on` of each wave file). Waves without an arrow between them can run",
        "in parallel.",
    ]
    rows = ["| Wave | Name | New integration flows | File |", "|---|---|---|---|"]
    for wave_id, fm in model.waves.items():
        flows = sorted(f["id"] for f in model.flows.values() if f.get("wave") == wave_id)
        rows.append(
            f"| {wave_label(wave_id)} | {fm.get('name', '')} | "
            f"{'<br>'.join(f'`{x}`' for x in flows) or '-'} | [{wave_id}](../model/waves/{wave_id}.md) |"
        )
    return page("Wave roadmap", intro, [("", lines)], ["## Waves", "", *rows])


def index() -> str:
    return "\n".join([
        HEADER,
        "# Diagrams",
        "",
        "Pictures of the information model, generated from the files in `model/`.",
        "GitHub draws them when you open a file below.",
        "",
        "| Diagram | Shows |",
        "|---|---|",
        "| [Object model](object-model.md) | Object types and the relationships between them, coloured by master tool |",
        "| [Mastership map](mastership.md) | Which tool masters which object type |",
        "| [Integration map](integrations.md) | Which tool feeds which, and in which wave |",
        "| [Wave roadmap](waves.md) | The order of the waves and the flows each one introduces |",
        "",
    ])


def render() -> dict[str, str]:
    model = Model()
    return {
        "README.md": index(),
        "object-model.md": object_model(model),
        "mastership.md": mastership(model),
        "integrations.md": integration_map(model),
        "waves.md": wave_roadmap(model),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--check", action="store_true", help="fail if diagrams/ is out of date")
    args = parser.parse_args()
    files = render()
    if args.check:
        stale = []
        for name, content in files.items():
            path = OUT / name
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                stale.append(name)
        extra = sorted(p.name for p in OUT.glob("*.md") if p.name not in files) if OUT.is_dir() else []
        if stale or extra:
            print("Diagrams are out of date: " + ", ".join(stale + extra))
            print("Run `python3 tools/generate_diagrams.py` and commit diagrams/.")
            return 1
        print("Diagrams are up to date.")
        return 0
    OUT.mkdir(exist_ok=True)
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"Wrote {len(files)} files to {OUT.relative_to(ROOT)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
