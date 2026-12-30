"""Reconcile published limits, nested plan budgets and hypothetical staff demand."""
from copy import deepcopy
import re

import pytest

from plans import CURRICULUM, export_nickel, heading_anchor, load_plans
from render.render_workload import COURSE, GROUP, LAB, LECTURE, OUTPUT, defense, render, student_row
from simulate_workload import STUDY


@pytest.fixture(scope="module")
def review():
    plans = {plan["week"]: plan for plan in load_plans().values()}
    config = export_nickel(STUDY / "scenarios.ncl")
    return plans, config, render(plans, config)


def test_course_budget_matches_constraint_and_scope(review):
    plans, _, page = review
    constraint = export_nickel(CURRICULUM.parent / "constraints/con/course-workload.ncl")["body"]
    assert "108 academic hours of 45 minutes, or 81 clock hours" in constraint
    assert f"Ten {LECTURE}-minute lectures and eleven {LAB}-minute labs use 48 hours" in constraint
    assert COURSE == 81 * 60
    assert sum(p.get(kind, {}).get("minutes", 0) for p in plans.values()
               for kind in ("lecture", "lab")) == 48 * 60
    assert "total 48 hours" in page and "33 for independent work" in page
    scope = (CURRICULUM / "scope.md").read_text()
    assert "Allow 20 for setup and catch-up including Lab 0 and 4.5 for nine quiz reviews" in scope
    assert "8.5 hours in reserve" in scope
    assert "20 hours for setup and catch-up" in page and "nine quizzes (4.5 hours)" in page
    assert "8.5 unallocated hours" in page


def test_nested_exercise_and_quiz_budgets(review):
    plans, _, page = review
    assert "90 | 180 | 80 | 15 | 5 + 10 + 35 + 50 = 100 (100 detailed) | 120 | 30 | Fits" in student_row(3, plans[3])
    assert "90 | 180 | 0 | 15 | 15 + 75 + 75 = 165 | 120 | 30 | Fits" in student_row(10, plans[10])
    assert "| 3 | Late rush | 97 | 70 | 6/9 |" in page
    assert "| 3 | Six earlier checks | 97 | 80 | 9/9 |" in page
    assert "| 5 | Unavailable" in page


def test_missing_minutes_do_not_increase_independent_allowance(review):
    _, config, _ = review
    page = render({1: dict(id="PLAN-01", week=1, lecture=dict(minutes=90))}, config)
    assert "90 | unknown | unknown | unknown | unknown | 120 | 0 | lab unknown" in page
    assert "2790 unallocated" in page and "8.5 unallocated hours" in page
    assert "Week 11 capacity is unknown" in page


def test_overrun_is_visible_even_when_session_budgets_fit(review):
    plans, _, _ = review
    plan = deepcopy(plans[3])
    plan["activities"][0]["minutes"] += 8
    assert "activities 8 over" in student_row(3, plan)
    plan["lab"]["tasks"][0][0] += 8
    assert "allocation 8 over" in student_row(3, plan)


def test_defense_slot_includes_scoring_and_transition(review):
    plans, _, page = review
    staffing = export_nickel(CURRICULUM.parent / "constraints/con/group-staffing.ncl")["body"]
    assert f"groups of {GROUP} students with one TA per group" in staffing
    pilot = (CURRICULUM.parent / "assessment/competency-evidence.md").read_text()
    assert "six-minute slot allows five minutes" in pilot and "transitions take the final minute" in pilot
    lab = plans[11]["lab"]
    assert [m for m, _ in lab["tasks"]] == [150, 30]
    assert "25 slots need 150 minutes, including 25 for scoring and transitions" in page
    assert "30 minutes remain for delays" in page
    assert "session runs 20 minutes over" in defense(lab, live=7)


def test_workload_links(review):
    _, _, page = review
    for link in set(re.findall(r"\]\(([^)]+)\)", page)):
        path, _, anchor = link.partition("#")
        target = OUTPUT.parent / path
        if path:
            assert target.is_file(), link
        if anchor:
            content = target.read_text() if path else page
            assert anchor in {heading_anchor(line.lstrip("# ")) for line in content.splitlines()
                              if line.startswith("#")}, link
