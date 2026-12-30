"""Review preparation at each demand and exercise boundary."""
if not __package__:
    import _bootstrap

import argparse
from collections import defaultdict

from course_coverage import prepares
from course_evidence import CourseEvidence
from format_views import format_page
from plans import CURRICULUM, generated_notice
from render.render_coverage import describe, first, plain
from render.render_prerequisites import lab_indexes, trace

OUTPUT = CURRICULUM.parent / "views/preparation.md"
INTRO = """# What preparation precedes each demand?

Start with the week of the exercise or check. Follow the numbered opportunities to inspect the source, action and help available.
Take unresolved assessment paths to [TASK-192](../../backlog/tasks/task-192%20-%20Verify-preparation-evidence-through-assessment-demands-across-weeks.md) with the [evidence review](../curriculum/reviews/README.md).

## How to read the findings

- **Verified gaps** count only Missing or Late results in the planned exercise review. Every week through use must explicitly review the item. A partial review leaves earlier coverage unknown.
- **Exercise entry** precedes the first activity. A step can rely on an earlier operation within that activity. A sibling exercise in the same lab may be skipped. Its teaching appears only for context. Numbers follow lecture then lab order, with #0 for the lecture summary. Covered means an earlier introduction or practice was mapped.
- **Demand paths** start at a specific use. Arrows follow indirect prerequisites. First introduction gives the earliest recorded week in the same evidence stream, including ties. Earlier introduction includes demonstrations. Suitable preparation also depends on the required performance, decision and guidance. A match marks a suitable earlier opportunity.
- **Incomplete evidence** leaves a demand unknown. Check for missing mappings, uncertain order, unspecified support or unresolved requirements. Only a before-session reading deadline guarantees precedence over the opening quiz. Planned and authored opportunities stay separate. Neither proves mastery.
- **Entry assumptions** record expected background. They supply no teaching evidence. [Introduction-only warnings](#introduction-only-warnings) flag items without mapped use in that stream.

| Week | Verified gaps | Exercise findings | Incomplete paths | All demand paths |
| ---: | ---: | ---: | ---: | ---: |"""


def identity(event):
    return event.item, event.unresolved, event.evidence


def context(event):
    text = describe(event, "../", labels=True)
    if event.scope_id:
        text += " · decision " + plain(event.scope_id)
    return text


def demand_line(demand, introductions, numbers):
    root, need = demand.path[0], demand.path[-1]
    kind = "Direct" if len(demand.path) == 1 else "Indirect"
    parts = [f"**{kind} · {demand.severity}**", root.evidence, plain(root.item), context(root)]
    for edge in demand.path[1:]:
        parts.append("→ " + " · ".join(plain(value) for value in (
            edge.item, edge.performance, edge.scope_id, edge.scope, edge.reason, edge.source) if value))
    if demand.cycle:
        parts.append("cycle")
    if need.unresolved:
        parts.append("unresolved endpoint")
    parts.extend([f"First introduction {first(introductions.get(identity(need), []))}",
                  "Introduced earlier" if demand.introduction == "earlier" else "Prior introduction unknown",
                  f"Preparation {demand.preparation}"])
    for label, events in (("Earlier", demand.earlier), ("Later", demand.later),
                          ("Order unknown", demand.uncertain)):
        refs = []
        for event in events:
            number = numbers[id(event)]
            match = label == "Earlier" and not demand.cycle and prepares(event, need)
            refs.append(f"[{number}](#opportunity-{number})" + (" (match)" if match else ""))
        if refs:
            parts.append(label + " " + ", ".join(refs))
    return "- " + " · ".join(parts)


def render(course):
    exercises, demands, introductions = defaultdict(list), defaultdict(list), defaultdict(list)
    for row in trace(course.plans, lab_indexes(course.plans)):
        exercises[row[1].week].append(row)
    used = set()
    for demand in course.demands:
        demands[demand.path[0].week].append(demand)
        used.add(identity(demand.path[-1]))

    opportunities = []
    for event in course.events:
        if event.role in ("introduce", "demonstrate"):
            introductions[identity(event)].append(event)
        if event.role in ("introduce", "demonstrate", "practise"):
            opportunities.append(event)
    numbers = {id(event): n for n, event in enumerate(opportunities, 1)}
    lines = [generated_notice("render_preparation.py", "design/plans/plan/PLAN-*/plan.ncl",
                              "design/assumptions/coverage.ncl", "design/curriculum/prerequisites.ncl",
                              "labs/lab-*/lab/lab.ncl"), "", INTRO]
    details = []
    for plan in sorted(course.plans.values(), key=lambda p: p["week"]):
        week, ident = plan["week"], plan["id"]
        rows, paths = exercises[week], demands[week]
        gaps = sum(status in ("Missing", "Late") for _, _, status, _ in rows)
        unknown = sum(d.severity == "unknown" for d in paths)
        lines.append(f"| [{week}](#week-{week}) | {gaps} | {len(rows)} | {unknown} | {len(paths)} |")
        details.extend([f"## Week {week}", "", f"[Weekly evidence](../plans/plan/{ident}/evidence.md)", ""])
        background = plan.get("inputs", {}).get("assumed", {}).get("background", [])
        if background:
            details.extend(["### Entry assumptions", ""])
            for claim in background:
                details.append("- " + " · ".join(plain(claim[k]) for k in ("item", "scope", "source")))
            details.append("")
        if rows:
            details.extend(["### Exercise entry and step assumptions", ""])
            for item, use, status, events in rows:
                details.append(f"- **{status}** · {plain(item)} · {use.describe()}")
                for event in events:
                    if event.role in ("introduce", "practice", "assessment"):
                        details.append("  - " + event.describe())
            details.append("")
        if paths:
            details.extend(["### Demand paths", ""])
            details.extend(demand_line(d, introductions, numbers) for d in paths)
            details.append("")
    lines.extend(["", *details, "## Introduction-only warnings", ""])
    warnings = []
    for key, events in introductions.items():
        if key not in used:
            refs = ", ".join(f"[{numbers[id(e)]}](#opportunity-{numbers[id(e)]})" for e in events)
            warnings.append(f"- {plain(key[0])} · {key[2]} · {first(events)} · {refs}")
    lines.extend(warnings or ["No introductions without mapped use."])
    lines.extend(["", "## Teaching opportunities", ""])
    for number, event in enumerate(opportunities, 1):
        lines.extend([f"### Opportunity {number}", "",
                      f"{plain(event.item)} · {event.evidence} · {context(event)}", ""])
    return "\n".join(lines).rstrip() + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the review is stale")
    args = parser.parse_args(argv)
    result = format_page(OUTPUT, render(CourseEvidence.load().preparation))
    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_text() != result:
            parser.error(f"Stale {OUTPUT}. Run render_preparation.py")
    else:
        OUTPUT.write_text(result)


if __name__ == "__main__":
    main()
