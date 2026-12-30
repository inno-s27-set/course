"""Verify assessment boundaries independently of private question text."""
from copy import deepcopy
import re
from urllib.parse import unquote

import pytest

from competency_model import load_competencies
from course_evidence import CourseEvidence
from plans import heading_anchor, scheduled_checks
from render.progression_view import progression_view
from render.render_assessment import OUTPUT, render
from render.weekly_intent import keys, label


@pytest.fixture(scope="module")
def review():
    course = CourseEvidence.load()
    data = load_competencies()
    return course, data, render(course, data)


def section(page, ident):
    return page.split(f"### {ident}\n", 1)[1].split("\n##", 1)[0]


def test_one_section_per_check_and_exact_preparation(review):
    course, _, page = review
    checks = [check["id"] for plan in course.plans.values() for check in scheduled_checks(plan)]
    assert re.findall(r"^### (CHECK@.*)$", page, re.M) == checks
    for demand in course.preparation.demands:
        event = demand.path[0]
        if len(demand.path) != 1 or "check" not in event.at or event.item.startswith("TOOL@"):
            continue
        body = section(page, event.at["check"])
        role = "Checks" if event.role == "check" else "Requires"
        for item in keys(event):
            rows = [line for line in body.splitlines() if line.startswith(f"- {role} · {label(item)} · ")]
            assert len(rows) == 1
            assert rows[0].endswith("Preparation " + demand.preparation)


def test_multiple_operations_and_unmatched_action(review):
    course, _, page = review
    mount = section(page, "CHECK@LAB-03//EX-04//mount-demo")
    assert "apply · Check beyond expectation · Proposed · explain · 2 operations" in mount
    assert "explain · Proposed · explain · 2 operations for this target · No earlier exact practice mapped" in mount
    progression = progression_view(course)
    assert "Check beyond expectation · apply" in progression
    for line in page.split("## Objectives without checks\n")[1].splitlines():
        if line.startswith("- "):
            assert line.split(" · ")[-1] in progression
    assert "No independent intermediate check mapped" in page


def test_sampling_and_exam_eligibility(review):
    _, _, page = review
    assert "Agreed · Sample · individual if selected · guidance guided" in section(
        page, "CHECK@LAB-07//EX-04//repeat-demo")
    assert "Optional practice · guidance unknown" in section(page, "CHECK@LAB-07//EX-04//claim")
    assert "Week 10 investigation" in page and "Week 11 defense" in page
    assert "Only those who pass early are excused" in page
    assert "verify-selection/intermediate` · No earlier exact practice mapped" in page
    assert "No exact performance specified" in page


def test_restricted_fields_cannot_change_public_review(review):
    course, data, page = review
    copy = CourseEvidence(deepcopy(course.plans))
    for plan in copy.plans.values():
        for check in scheduled_checks(plan):
            check.update(dict.fromkeys(["prompt", "expected", "hint", "ta-instructions", "limitations",
                                        "student", "answers", "criteria"], "PRIVATE"))
            if "sampling" in check:
                check["sampling"].update(scope="PRIVATE", support="PRIVATE")
            for op in check["operations"]:
                op.update(action="PRIVATE", result="PRIVATE")
                if "review-gap" in op:
                    op["review-gap"] = "PRIVATE"
    policy = deepcopy(data)
    for criterion in policy["final"]:
        criterion["criterion"] = "PRIVATE"
    assert render(copy, policy) == page
    assert "At least one operation needs target review." in page
    assert "No exact assessment target mapped." in page


def test_assessment_links(review):
    _, _, page = review
    for link in set(re.findall(r"\]\(([^)]+)\)", page)):
        path, _, anchor = link.partition("#")
        target = OUTPUT.parent / unquote(path)
        if path:
            assert target.is_file(), link
        if anchor and "wiki/" not in path:
            content = target.read_text() if path else page
            assert anchor in {heading_anchor(line.lstrip("# ")) for line in content.splitlines()
                              if line.startswith("#")}, link
