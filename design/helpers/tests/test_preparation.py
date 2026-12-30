"""Reconcile the weekly preparation review with both evidence boundaries."""
from collections import Counter
import re
from urllib.parse import unquote

from course_coverage import Event, analyze
from course_evidence import CourseEvidence
from render.render_coverage import plain
from render.render_preparation import OUTPUT, render
from render.render_prerequisites import trace


def test_all_paths_and_exercise_findings_survive_the_weekly_grouping():
    snapshot = CourseEvidence.load()
    course = snapshot.preparation
    page = render(course)
    paths = [row for row in page.splitlines() if row.startswith(("- **Direct ·", "- **Indirect ·"))]
    assert len(paths) == len(course.demands)
    for row, demand in zip(paths, course.demands, strict=True):
        root = demand.path[0]
        kind = "Direct" if len(demand.path) == 1 else "Indirect"
        assert f"**{kind} · {demand.severity}** · {root.evidence} · {plain(root.item)} · [W{root.week}]" in row
        assert plain(root.source) in row
        for edge in demand.path[1:]:
            assert "→ " + plain(edge.item) in row
            assert plain(edge.source) in row
        assert f"Preparation {demand.preparation}" in row
        assert ("Introduced earlier" in row) == (demand.introduction == "earlier")
        assert ("unresolved endpoint" in row) == demand.path[-1].unresolved
        assert row.count("](#opportunity-") == sum(map(len, (demand.earlier, demand.later, demand.uncertain)))

    labs = {p["week"]: {p["lab"]["id"]: p["lab"], **p["exercises"]}
            for p in snapshot.plans.values() if "id" in p.get("lab", {})}
    expected = Counter(f"- **{status}** · {item} · {use.describe()}"
                       for item, use, status, _ in trace(snapshot.plans, labs))
    actual = Counter(row for row in page.splitlines() if re.match(r"^- \*\*[^*]+\*\* · [^·]+ · W\d+ ", row))
    assert actual == expected
    assert expected
    headings = {row.lstrip("# ").lower().replace(" ", "-") for row in page.splitlines() if row.startswith("#")}
    for link in set(re.findall(r"\]\(([^)]+)\)", page)):
        path, _, anchor = link.partition("#")
        if path:
            assert (OUTPUT.parent / unquote(path)).is_file(), link
        else:
            assert anchor in headings, link


def test_performance_support_decision_and_review_boundaries():
    plan = dict(id="PLAN-01", week=1)

    def event(role, timing, evidence="planned", **kwargs):
        point = dict(plan=plan["id"], location="lab", timing=timing, anchor=timing)
        return Event("A", role, point, "source", evidence, **kwargs)

    events = [
        event("introduce", "before-lab", "authored"),
        event("introduce", "before-lab"),
        event("practise", "before-lab", guidance="guided", scope_id="choose",
              performance="apply", support="supplied example"),
        event("demonstrate", "unknown"),
        event("check", "week-end", scope_id="choose", performance="apply", guidance="independent"),
        event("check", "week-end", scope_id="choose", performance="changed-case", guidance="independent"),
        event("check", "week-end", scope_id="other", performance="apply", guidance="independent"),
    ]
    graph = [dict(item="A", requires=[dict(item="A", source="self", reason="loop")])]
    page = render(analyze({1: plan}, graph, event_source=lambda _: events))
    checks = [line for line in page.splitlines() if line.startswith("- **Direct") and " · check · " in line]
    assert len(checks) == 3
    assert "Preparation sufficient" in checks[0] and "(match)" in checks[0]
    assert all("Preparation unknown" in row and "(match)" not in row for row in checks[1:])
    assert all("Order unknown" in row and "#opportunity-1)" not in row for row in checks)
    assert "guidance guided · supplied example" in page
    assert "decision other" in checks[-1]
    assert " · cycle · " in page
    without_cycle = render(analyze({1: plan}, event_source=lambda _: events))
    assert " · authored · W1 · [1](#opportunity-1)" in without_cycle
    assert " · planned · W1 · [2](#opportunity-2)" not in without_cycle
    assert "| [1](#week-1) | 0 | 0 |" in page
