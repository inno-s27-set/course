"""Generate the proposed scope review with Python 3.11+."""
import argparse
from pathlib import Path
import tomllib

ROOT = Path(__file__).resolve().parent
ROUTINE = [(15, "the quiz"), (20, "fork and setup"),
           (25, "peer review"), (20, "recovery and debrief")]
FIELDS = {"title", "notes", "swp", "requires", "decision", "tasks", "level", "check", "limit"}
LEVELS = {"Remember", "Understand", "Apply", "Analyze", "Evaluate", "Create"}


def render(weeks):
    if len(weeks) != 11 or next(iter(weeks)) != "setup" or list(weeks)[-2:] != ["workshop", "defense"]:
        raise ValueError("Expected eleven sessions ending with the workshop and defense")
    seen = {}
    sections = []
    contact = 0
    for number, (key, week) in enumerate(weeks.items(), 1):
        if set(week) != FIELDS or not all(week[f] for f in FIELDS - {"requires"}):
            raise ValueError(f"{key} needs a complete problem, outcome and check")
        if week["level"] not in LEVELS or not (ROOT / (week["notes"] + ".md")).is_file():
            raise ValueError(f"{key} has an invalid level or topic link")
        missing = set(week["requires"]) - seen.keys()
        if missing:
            raise ValueError(f"{key} needs earlier weeks for {sorted(missing)}")
        prior = ", ".join(str(seen[p]) for p in week["requires"]) or "none"
        seen[key] = number
        tasks = week["tasks"]
        if any(type(m) is not int or m <= 0 or not name for m, name in tasks):
            raise ValueError(f"Invalid activity in {key}")
        if 2 <= number <= 9 and len(tasks) not in (2, 3):
            raise ValueError(f"{key} needs two or three required investigations")
        minutes = sum(m for m, _ in tasks)
        overhead = sum(m for m, _ in ROUTINE) if 2 <= number <= 9 else 0
        if minutes + overhead != 180:
            raise ValueError(f"{key} allocates {minutes + overhead} of 180 lab minutes")
        lecture = key != "defense"
        contact += (90 if lecture else 0) + minutes + overhead
        label = "Lecture" if lecture else "Defense"
        sections.extend([
            f"## Week {number} — {week['title']}", "",
            f"**[Topic notes]({week['notes']}.md)** · {week['swp']} · Prerequisite weeks — {prior}", "",
            f"**{label}** — {week['decision']}", "",
            *[f"- {m} min — {name}." for m, name in tasks], "",
            f"**{week['level']}** — {week['check']}", "",
            f"**Depth limit** — {week['limit']}", "",
        ])
    routine = ", ".join(f"{m} for {name}" for m, name in ROUTINE)
    reserve = 81 - contact / 60 - 20 - 4.5 - 5
    if reserve != 3.5:
        raise ValueError("Unexpected independent study budget")
    intro = (ROOT / "scope-intro.md").read_text().format(
        routine=routine, contact_hours=contact / 60, reserve=reserve
    )
    return intro + "\n" + "\n".join(sections).replace(". ", ".\n").replace("? ", "?\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the view is stale")
    args = parser.parse_args()
    view = ROOT / "scope.md"
    result = render(tomllib.loads((ROOT / "scope.toml").read_text()))
    if args.check:
        if not view.exists() or view.read_text() != result:
            parser.error("Regenerate with python3 design/render_scope.py")
    else:
        view.write_text(result)
