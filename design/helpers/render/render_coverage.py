"""Generate the instructor review of teaching and preparation before use."""
if not __package__:
    import _bootstrap

import argparse
from collections import Counter, defaultdict
from html import escape

from course_coverage import check_rollups, compare, load_course
from catalog_records import load_records
from format_views import format_page
from plans import CURRICULUM, course_terms, generated_notice
from render.render_scope import catalogue_link

OUTPUT = CURRICULUM.parent / "coverage.md"
INTRO = """# Preparation before use

Use the [catalogue](#catalogue) to find the first mapped opportunities and demands.
Follow the item number to inspect every use, including later gaps.
See the [teaching model](model.md) and [regeneration guide](helpers/README.md#review-preparation-before-use).

## Lifecycle

| Role | What counts |
| --- | --- |
| Mention | Naming an item or using a tool incidentally earns no teaching credit. |
| Introduce | Explain meaning and purpose. Legacy introductions may also represent demonstrations. |
| Demonstrate | Model an application. |
| Practise | Students apply the item. Guided practice supplies or supports decisions. Independent practice leaves them to students. |
| Assume | Require prior knowledge without teaching it. |
| Check | Elicit evidence only for the sampled action. |

## Locations

| Location | How to count evidence |
| --- | --- |
| Wiki | Availability, membership and links alone earn no credit. |
| Assigned reading | Count the assigned explanation or demonstration at scheduled completion and trace its prerequisites. |
| Lecture or lab | Either can teach. Respect exercise entry and ordered operations. Unordered links cannot establish precedence. |
| Outside class | Finishing an exercise continues it. Revision revisits earlier work. |
| Exercise or quiz | Match prior opportunities to the reasoning and tools each question checks. |
| Exam | Record assumptions separately from grading criteria. |
| Software Project | Separate justified expectations from observations within their recorded scope. |

## Findings

These findings are advisory.
An error calls for earlier instruction or relevant practice before independent assessment.
For warnings, check guided practice, performance fit and whether introduced items get used.
For unknowns, resolve missing identities, order, support or review limits before inferring absence.
Planned opportunities cannot establish mastery.
"""


def plain(value):
    if isinstance(value, dict):
        value = value["unresolved"]
    return escape(" ".join(value.split()), quote=False).replace("|", "&#124;").replace("[", "&#91;")


def point(at):
    details = [at["location"], at["anchor"]]
    for key in ("exercise", "activity", "operation", "check", "timing"):
        if key in at and at[key] != at["anchor"]:
            details.append(f"{key} {at[key]}")
    return plain(" · ".join(details))


def first(events):
    """Keep tied or incomparable candidates in the earliest week."""
    if not events:
        return "—"
    week = min(e.week for e in events)
    candidates = [e for e in events if e.week == week]
    count = sum(not any(compare(other.at, e.at) == -1 for other in candidates)
                for e in candidates)
    return f"W{week}" + (f" × {count}" if count > 1 else "")


def describe(event):
    at = event.at
    plan = at["plan"]
    fields = [point(at), event.role, event.performance, event.guidance,
              event.scope, event.support, event.source, event.reason]
    for use in event.occurrences:
        fields.append(" · ".join(filter(None, [use.at["operation"], ", ".join(use.actions)])))
    if event.actions and not event.occurrences:
        fields.append("knowledge " + ", ".join(event.actions))
    if event.changed_case is not None:
        fields.append("changed case" if event.changed_case else "same case")
    if event.item.startswith("CMP:") and ("operation" in at or at["location"] == "quiz"):
        fields.append("proficiency unresolved")
    if event.legacy_intro:
        fields.append("form unspecified")
    return (f"[W{event.week}](plans/plan/{plan}/README.md) · [limits](#{plan.lower()}) · {fields[0]} · "
            + " · ".join(plain(s) for s in fields[1:] if s))


def judgement(demand):
    return f"{demand.introduction} / {demand.preparation}"


def detail(demand):
    root = demand.path[0]
    parts = [f"**{demand.severity}** · {judgement(demand)}", describe(root)]
    for edge in demand.path[1:]:
        parts.append("→ " + " · ".join(plain(s) for s in (
            edge.item, edge.performance, edge.scope, edge.reason, edge.source) if s))
    if demand.cycle:
        parts.append("cycle")
    if demand.path[-1].unresolved:
        parts.append("uncatalogued")
    for label in ("earlier", "later", "uncertain"):
        events = getattr(demand, label)
        if events:
            refs = dict.fromkeys(f"W{e.week} {e.role}" for e in events)
            parts.append(f"{label} teaching " + ", ".join(refs))
    return " · ".join(parts)


def render(course):
    catalogue = set(course_terms()) | load_records(
        CURRICULUM.parent / "competencies/cmp", kind="competency", prefix="CMP").keys()
    events, demands = defaultdict(list), defaultdict(list)
    for e in check_rollups(course.events):
        events[e.item, e.unresolved, e.evidence].append(e)
    for d in course.demands:
        e = d.path[-1]
        demands[e.item, e.unresolved, e.evidence].append(d)

    keys = events.keys() | demands.keys()
    catalogue.update(item for item, unresolved, _ in keys if not unresolved and item.startswith("LVL@"))
    items = sorted({(item, False) for item in catalogue} |
                   {(item, unresolved) for item, unresolved, _ in keys},
                   key=lambda pair: (pair[1], pair[0]))
    counts = Counter(d.severity for d in course.demands)
    states = Counter()
    rows, details = [], []
    findings = []
    for number, (item, unresolved) in enumerate(items, 1):
        folder = "competencies/cmp" if item.startswith("CMP:") else "wiki"
        name = plain(item) if unresolved else catalogue_link(item, folder, "")
        link = f"[{number}](#item-{number})"
        details.extend([f"### Item {number}", "", name, ""])
        for evidence in ("planned", "authored"):
            key = item, unresolved, evidence
            history, uses = events[key], demands[key]
            roles = defaultdict(list)
            for e in history:
                roles[e.guidance if e.role == "practise" else e.role].append(e)
            for d in uses:
                roles["direct" if len(d.path) == 1 else "indirect"].append(d.path[-1])
            state = "used" if uses else (
                "introduced only" if roles["introduce"] or roles["demonstrate"] else "unused")
            states[state] += 1
            if state == "introduced only":
                findings.append(f"- Warning · {link} {name} · {evidence} introduction without mapped use")
            for d in uses:
                if d.severity in ("error", "warning"):
                    findings.append(f"- {link} {name} · {evidence} · {detail(d)}")
            milestones = [first(roles[r]) for r in (
                "introduce", "demonstrate", "guided", "independent", "unknown",
                "assume", "direct", "indirect", "check")]
            outcomes = "<br>".join(dict.fromkeys(map(judgement, uses))) or "— / —"
            rows.append("| " + " | ".join([link, name, evidence, *milestones, state, outcomes]) + " |")
            details.extend([f"**{evidence.capitalize()} · {state}**", ""])
            for e in history:
                if e.role in ("mention", "introduce", "demonstrate"):
                    details.append("- " + describe(e))
            for d in uses:
                path = " → ".join(plain(e.item) for e in d.path)
                details.append(f"- {path} · {detail(d)}")
            if history or uses:
                details.append("")

    lines = [generated_notice("render_coverage.py",
                              "design/plans/plan/PLAN-*/plan.ncl",
                              "design/plans/plan/PLAN-*/coverage.ncl",
                              "design/assumptions/coverage.ncl",
                              "design/curriculum/prerequisites.ncl"), "", INTRO,
             f"{len(course.plans)} weeks · {len(catalogue)} catalogue items · "
             f"{len(items) - len(catalogue)} uncatalogued requirements.",
             "", "| Demand paths | Errors | Warnings | Unknown | OK |",
             "| --- | --- | --- | --- | --- |",
             f"| {len(course.demands)} | {counts['error']} | {counts['warning']} | "
             f"{counts['unknown']} | {counts['ok']} |", "",
             f"Across planned and authored rows, {states['used']} are used, "
             f"{states['introduced only']} introduced only and {states['unused']} unused.",
             "Introduction-only warnings are separate from demand counts.", "",
             *(findings or ["No mapped errors or warnings."]), "",
             "## Catalogue", "",
             "Weeks show the earliest mapped candidates. Multiplicity includes ties and uncertain order.",
             "Direct use includes assumptions, practice and checks. Indirect use follows prerequisite paths.",
             "A dash means no mapped milestone or no applicable demand. Unused means no mapped use in that evidence stream.",
             "Introduction and preparation pairs summarize all demands. Only strictly earlier opportunities in the same stream count.",
             "", "| Item | Name | Evidence | Intro | Demo | Guided | Independent | Guidance unknown | Assume | Direct | Indirect | Check | Use | Introduction / preparation |",
             "| " + " --- |" * 14, *rows, "", "## Evidence by item", "",
             "Each demand shows severity, introduction / preparation, location, role, performance, guidance and available context.",
             "Arrows lead from the activity item to its prerequisites. See [weekly limits](#weekly-limits) for evidence boundaries.", "",
             *details, "## Weekly limits", ""]
    for plan in sorted(p["id"] for p in course.plans.values()):
        review = course.reviews.get(plan)
        lines.extend([f"### {plan}", ""])
        if review is None:
            lines.extend(["No weekly review.", ""])
            continue
        lines.extend([f"[Review source](plans/plan/{plan}/coverage.ncl)", ""])
        for row in review.get("reviews", []):
            lines.append("- " + " · ".join([row["evidence"], row["status"], point(row["through"]),
                                             plain(row["scope"]), plain(row["limits"]), plain(row["source"])]))
        for kind in ("entry", "diagnostics", "assumptions"):
            for row in review.get(kind, []):
                lines.append(f"- {kind} · " + " · ".join(plain(row[k]) for k in (
                    "item", "scope", "justification", "observed", "source") if k in row))
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the report is stale")
    args = parser.parse_args(argv)
    result = format_page(OUTPUT, render(load_course()))
    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_text() != result:
            parser.error(f"Stale {OUTPUT}. Run render_coverage.py")
    else:
        OUTPUT.write_text(result)


if __name__ == "__main__":
    main()
