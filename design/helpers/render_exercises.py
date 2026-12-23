"""Generate the exercise catalogue and individual Markdown pages from EX sources."""
import argparse

from exercises import catalogue
from plans import HELPERS, ITEM_FOLDERS


def link(ref):
    folders = {**ITEM_FOLDERS, "CMP": "competencies/cmp", "TOOL": "tools/tool"}
    folder = folders.get(ref.partition("-")[0])
    return f"[{ref}](../../{folder}/{ref}.md)" if folder else ref


def render(ref, record):
    lines = [f"# {record['title']}", "", f"<!-- Generated from {ref}.ncl by render_exercises.py -->", ""]
    if record.get("description"):
        lines.extend([record["description"].strip(), ""])
    for heading, text in record.get("sections", {}).items():
        lines.extend([f"## {heading}", "", text.strip(), ""])
    if "lab" in record:
        lab = record["lab"]
        location = f"`{lab}/{record['directory']}`" if "directory" in record else lab
        lines.extend([f"**Lab** · {location} · {record['implementation']}", "",
                      "## Required capabilities", ""])
        for key, value in record["capabilities"].items():
            lines.append(f"- **{key}** — {value}")
        if not record["capabilities"]:
            lines.append("No software required.")
        lines.append("")
    if record["entry_requirements"]:
        lines.extend(["## Prior learning for the expected path", "",
                      ", ".join(map(link, record["entry_requirements"])), ""])
    for group in ("outcomes", "activities"):
        if not record.get(group):
            continue
        lines.extend([f"## {group.title()}", ""])
        for entry in record[group]:
            outcome = group == "outcomes"
            detail = entry["level"] if outcome else f"{entry['minutes']} min"
            lines.extend([f"### {entry['id']} · {detail}", "",
                          entry["action" if outcome else "task"], ""])
            fields = ("items", "targets", "rationale", "requires", "criterion", "limit") if outcome else (
                "actor", "outcomes", "requires", "support", "supplied", "decisions", "results",
                "teaching", "entry_requirements")
            for key in fields:
                value = entry.get(key)
                if not value:
                    continue
                if isinstance(value, dict):
                    value = ", ".join(f"{link(k)} ({link(v)})" for k, v in value.items())
                elif isinstance(value, list):
                    value = ", ".join(map(link, value)) if key in ("items", "targets", "requires", "outcomes", "entry_requirements") else " ".join(value)
                label = key.replace("_", " ").capitalize()
                lines.append(f"- **{label}** — {value}")
            lines.append("")
            if not outcome:
                lines.extend(["**Expected operations**", ""])
                for number, op in enumerate(entry["operations"], 1):
                    lines.append(f"{number}. {op['action']} {op['result']} ({op['role']})")
                    if not op.get("tools"):
                        lines.append("   - Tools — " + ("None" if "tools" in op else "Unknown"))
                    for field in ("tools", "requires", "introduces", "practises"):
                        if op.get(field):
                            lines.append(f"   - {field.capitalize()} — " + ", ".join(map(link, op[field])))
                lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def generate(design=HELPERS.parent, check=False):
    folder = design / "exercises/ex"
    pages = {}
    index = []
    for ref, record in catalogue(design).items():
        pages[folder / f"{ref}.md"] = render(ref, record)
        index.append(f"- [{record['title']}](ex/{ref}.md)")
    if orphans := set(folder.glob("EX-*.md")) - pages.keys():
        raise ValueError(f"Missing exercise sources for {sorted(orphans)}")
    guide = folder.parent / "README.md"
    start, end = "<!-- Exercises -->", "<!-- End exercises -->"
    before, marker, rest = guide.read_text().partition(start)
    _, closing, after = rest.partition(end)
    if not marker or not closing:
        raise ValueError(f"Missing exercise index markers in {guide}")
    pages[guide] = before + "\n".join([start, "", *index, "", end]) + after
    for path, content in pages.items():
        if check:
            if not path.exists() or path.read_text() != content:
                raise ValueError(f"Stale {path}. Regenerate with render_exercises.py")
        else:
            path.write_text(content)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    try:
        generate(check=parser.parse_args().check)
    except ValueError as error:
        parser.error(str(error))
