"""Exercise the student wire contract against the real course and private canaries."""
from copy import deepcopy
import json

import pytest

from course_evidence import CourseEvidence
from explorer.student import TYPES, build, types, validate
from plans import scheduled_checks
from render.student_weeks import catch_up


@pytest.fixture(scope="module")
def export():
    course = CourseEvidence.load()
    return course, build(course)


def test_deterministic_public_data(export):
    course, payload = export
    assert TYPES.read_text() == types()
    plans = deepcopy(course.plans)
    for plan in plans.values():
        plan.update(student="PRIVATE_PERSON", feedback="person@example.org", source="../../private/notes.md")
        for check in scheduled_checks(plan):
            check.update(prompt="PRIVATE_QUIZ", answers="PRIVATE_KEY", **{"ta-instructions": "PRIVATE_TA"})
            for op in check["operations"]:
                op.update(action="PRIVATE_SOLUTION", result="PRIVATE_RESULT")
    assert build(CourseEvidence(dict(reversed(plans.items())))) == payload
    data = validate(payload)
    assert [w["number"] for w in data["weeks"]] == list(range(1, 12))
    volume = next(i for i in data["items"] if i["title"] == "Named volume")
    assert any(a["item"] == volume["id"] and a["week"] == "PLAN-03" and a["kind"] == "Practice"
               for a in data["activities"])
    assert {"Independent", "Guided", "Reuse", "Demonstration"} <= {a["kind"] for a in data["activities"]}


def test_shared_edit_and_partial_week(export):
    plans = deepcopy(export[0].plans)
    plan = plans["persistence"]
    plan["lecture"]["question"] = "What changes if the mount moves?"
    plan.pop("outcomes", None)
    guide = "\n".join(catch_up(plan, plans))
    week = validate(build(CourseEvidence(plans)))["weeks"][2]
    assert week["problem"] == plan["lecture"]["question"] and week["problem"] in guide
    assert week["goal"] == "Learning goal still to be confirmed." and week["goal"] in guide


@pytest.mark.parametrize("collection,key,value", [
    ("items", "resource", "../../wiki/../private/quiz.md"),
    ("items", "resource", "javascript:alert(1)"),
    ("items", "procedure", "https://private.invalid/quiz"),
    ("items", "members", ["missing"]), ("items", "id", "temporary"),
    ("items", "solution", "HIDDEN"), ("activities", "item", "missing"),
    ("weeks", "earlier", ["missing"]), ("weeks", "revision", "../staff.md"),
    ("weeks", "goal", "person@example.org"), ("weeks", "problem", "../../labs/private/key.md"),
])
def test_reject_invalid_payload(export, collection, key, value):
    data = json.loads(export[1])
    data[collection][0][key] = value
    with pytest.raises(ValueError):
        validate(json.dumps(data))
