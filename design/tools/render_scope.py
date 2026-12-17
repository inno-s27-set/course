"""Generate the proposed scope review with Python 3.11+."""
import argparse
from pathlib import Path
import tomllib

TOOLS = Path(__file__).resolve().parent
CURRICULUM = TOOLS.parent / "curriculum"
PILOT = TOOLS.parent / "pilots" / "week7"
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
        if week["level"] not in LEVELS or not (CURRICULUM / (week["notes"] + ".md")).is_file():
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
    intro = (CURRICULUM / "scope-intro.md").read_text().format(
        routine=routine, contact_hours=contact / 60, reserve=reserve
    )
    return intro + "\n" + "\n".join(sections).replace(". ", ".\n").replace("? ", "?\n")


def render_pilot(weeks, pilot):
    key = pilot["week"]
    if key != "count" or list(weeks).index(key) != 6:
        raise ValueError("Expected the counting pilot in week 7")
    week = weeks[key]
    outcomes, activities, checks = (pilot[k] for k in ("outcomes", "activities", "checks"))
    ids = set()
    for item in outcomes + activities + checks:
        if not item["id"] or item["id"] in ids:
            raise ValueError(f"Missing or duplicate ID: {item['id']}")
        ids.add(item["id"])

    known = set()
    for outcome in outcomes:
        missing = set(outcome["requires"]) - known
        if missing or outcome["level"] not in LEVELS:
            raise ValueError(f"Invalid level or prerequisite for {outcome['id']}: {missing}")
        known.add(outcome["id"])
    for label, records in (("activities", activities), ("checks", checks)):
        covered = set()
        for item in records:
            refs = set(item["outcomes"])
            if not refs or refs - known or len(refs) != len(item["outcomes"]):
                raise ValueError(f"Invalid outcome references in {item['id']}")
            covered.update(refs)
        if covered != known:
            raise ValueError(f"Missing {label} for {known - covered}")

    steps = {a["id"]: a for a in activities}
    eligible = set()
    for check in checks:
        if "checkpoint" in check:
            step = steps.get(check["checkpoint"])
            if not step or not set(step["outcomes"]).intersection(check["outcomes"]):
                raise ValueError(f"Invalid eligible checkpoint for {check['id']}")
            eligible.add(step["id"])

    totals = [0] * len(week["tasks"])
    first = {}
    for position, step in enumerate(activities):
        n, minutes = step["investigation"], step["minutes"]
        if type(n) is not int or not 1 <= n <= len(totals) or any(totals[n:]):
            raise ValueError(f"Invalid investigation order at {step['id']}")
        if type(minutes) is not int or minutes <= 0:
            raise ValueError(f"Invalid duration at {step['id']}")
        totals[n - 1] += minutes
        for ref in step["outcomes"]:
            first.setdefault(ref, position)
    for outcome in outcomes:
        if any(first[p] >= first[outcome["id"]] for p in outcome["requires"]):
            raise ValueError(f"Activity precedes prerequisite for {outcome['id']}")
    if {steps[key]["investigation"] for key in eligible} != set(range(1, len(totals) + 1)):
        raise ValueError("Each investigation needs an eligible practical checkpoint")
    if totals != [m for m, _ in week["tasks"]]:
        raise ValueError(f"Week 7 activity minutes {totals} disagree with scope.toml")

    prior = " and ".join(str(n) for n, k in enumerate(weeks, 1) if k in week["requires"])
    lines = [
        "# Week 7 · Counting students by exercise", "",
        "<!-- Generated by render_scope.py from week7.toml and scope.toml. -->", "",
        "These outcomes and timings are provisional pending the [live pilot](../../topics/database.md#week-7-live-pilot-prerequisites).",
        "See the [instructor guide](#instructor-guide) and [assessment coverage](#assessment-coverage).", "",
        "## Curriculum inventory", "",
        f"**{week['swp']}** — {pilot['problem']}", "",
        f"**Lecture** — {week['decision']}", "",
        f"Prerequisite weeks — {prior}.",
        "Students have practiced persistence, request correlation, source navigation, debugging and deployment.",
        pilot["materials"], pilot["help"], "",
        "| Outcome | Bloom level | Requires | Student action | Satisfactory evidence | Depth limit |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for o in outcomes:
        needs = ", ".join(o["requires"]) or "Lecture"
        lines.append(f"| {o['id']} | {o['level']} | {needs} | {o['action']} | {o['criterion']} | {o['limit']} |")
    lines.extend([
        "", "## Instructor guide", "",
        "Start with the faulty build on staging and the [student instructions](../../curriculum/weeks.md#week-7-example-to-pilot).",
        f"Allow {sum(totals)} minutes for the two investigations within the three-hour session.",
        "Count shared activities once and measure TA time separately.",
        "During the pilot, record delays and which steps required help.",
        "Students can request a [practical check](../../assessment/assessment.md#requesting-a-practical-check) at either marked step.",
        "Serve scheduled and overdue requests before early requests.", "",
    ])
    for n, minutes in enumerate(totals, 1):
        title = week["tasks"][n - 1][1].split("?")[0]
        lines.extend([
            f"### {title}? · {minutes} minutes", "",
            "| Minutes | Student action and expected observation | Support and pilot notes | Outcomes |",
            "| ---: | --- | --- | --- |",
        ])
        for a in activities:
            if a["investigation"] == n:
                label = "**Eligible for a practical check**" if a["id"] in eligible else "**Practice**"
                lines.append(f"| {a['minutes']} | {label} — {a['task']} | {a['support']} | {', '.join(a['outcomes'])} |")
        lines.append("")
    lines.extend([
        "## Assessment coverage", "",
        "Use the criteria for feedback during practice.",
        "A TA samples a completed checkpoint during an [individual check](../../assessment/assessment.md#frequency).",
        "Participation counts toward the lab pass requirement even with guidance.",
        "There is no requirement to observe every outcome for each student.",
        "Only the [API cases and report completeness](../../assessment/assessment.md#week-7-counting-checks) earn lab points.", "",
        "| Evidence type | Related outcomes | What to check | Limits of the evidence |",
        "| --- | --- | --- | --- |",
    ])
    for c in checks:
        lines.append(f"| {c['kind']} | {', '.join(c['outcomes'])} | {c['evidence']} | {c['limit']} |")
    return "\n".join(line if line.startswith(("|", "<!--")) else line.replace(". ", ".\n") for line in lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the view is stale")
    args = parser.parse_args()
    weeks = tomllib.loads((CURRICULUM / "scope.toml").read_text())
    pilot = tomllib.loads((PILOT / "week7.toml").read_text())
    views = {
        CURRICULUM / "scope.md": render(weeks),
        PILOT / "week7.md": render_pilot(weeks, pilot),
    }
    for view, result in views.items():
        if args.check:
            if not view.exists() or view.read_text() != result:
                parser.error(f"Stale {view.name}. Regenerate with python3 design/tools/render_scope.py")
        else:
            view.write_text(result)
