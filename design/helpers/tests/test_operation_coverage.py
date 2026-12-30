"""Follow the same exported solution through scheduling, review and progression."""
import pytest

from course_coverage import analyze, scheduled_events
from plans import (HELPERS, check_targets, check_tools, operation_tools, entry_requirements, export_nickel, load_registry,
                   prepare_check, validate_operation)
from render.progression import occurrences, preparation_gaps, weekly_outcomes
from render.render_coverage import describe
from render.render_scope import teaching_rows


def bound(level, tool, *other, evidence=None):
    return dict(environment=[*other, tool], bindings=[dict(level=level, choices=[tool])],
                evidence=evidence or [])


@pytest.fixture
def example():
    return export_nickel(HELPERS / "fixtures/operation-checks.ncl")


def test_index_preserves_sources_and_roles(tmp_path):
    source = tmp_path / "index.ncl"
    source.write_text(f'''let data = import "{HELPERS}/fixtures/operation-checks.ncl" in
        (import "{HELPERS.parent}/curriculum/knowledge-index.ncl") [] [{{
          id = "PLAN-04",
          spec = {{
            lecture.activities = [data.activity],
            lab.exercises.EX-03 = data.exercise,
            quiz-questions = (import "{HELPERS.parent}/contracts.ncl").ordered data.quiz.checks-order data.quiz.checks,
          }},
        }}]''')
    index = export_nickel(source)
    level, = index["levels"].values()
    assert [use["guidance"] for use in level["practises"]] == ["guided"]
    assert [use["timing"] for use in level["checks"]] == ["quiz-start"] * 2 + ["checkpoint"] * 2
    assert level["checks"][2]["operation"] == "OP@LAB-04//EX-03//CHECK:route//match"
    assert level["checks"][2]["source"] == "CHECK@LAB-04//EX-03//route"
    assert [row["source"] for row in level["check-sources"]] == [
        "CHECK@QUIZ-04//probe", "CHECK@QUIZ-04//paper",
        "CHECK@LAB-04//EX-03//route", "CHECK@LAB-04//EX-03//event"]
    address, port, rule = (index["by-id"][key] for key in index["order"])
    assert len(address["requires"]) == 5 and not address["checks"]
    assert port["practises"][0]["actions"] == ["recognize", "explain"]
    assert rule["checks"][0]["actions"] == ["apply"]


def test_trace_operations_and_count_each_assessment_once(example):
    activity = example["activity"]
    op, = activity["operations"]
    registry = load_registry(HELPERS.parent)
    validate_operation(op, "student", "probe")
    check = example["exercise"]["checkpoint"]["checks"][0]
    first, last = check["operations"]
    item = last["knowledge"][0]["item"]
    first.update(knowledge=[dict(item=item, actions=["recall"])], assesses=[item, op["practises"][-1]])
    check.update(checkpoint="EX@LAB-04//EX-03", guidance="independent")
    prepare_check(check, registry)
    assert check_targets(check) == ([k["item"] for k in last["knowledge"]], op["practises"][-1:])
    activity.update(exercise=check["checkpoint"], id="ACT@LAB-04//EX-03//probe")
    plan = dict(id="PLAN-04", week=4, activities=[activity], checks=[check],
                exercises={check["checkpoint"]: {}})
    course = analyze({4: plan})
    checks = [e for e in course.events if e.role == "check" and e.item == item]
    assert [(e.at["operation"], e.actions) for e in checks] == [
        (first["id"], ("recall",)), (last["id"], ("recognize", "explain"))]
    assert all(e.guidance == "independent" and e.source == check["id"] for e in checks)
    demands = [d for d in course.demands if d.path[0].role == "check"]
    assert len(demands) == 3
    assert demands[0].path[0].actions == ("recall", "recognize", "explain")
    assert all([e.role for e in d.earlier] == ["practise"] for d in demands)
    assert all(e.role == "mention" for e in course.events if e.item in operation_tools(op))
    assert not any(d.path[0].item in operation_tools(op) for d in course.demands)
    assert [e.role for e in course.events if e.item in op["requires"]] == ["assume", "assume"]
    assert entry_requirements([activity]) == op["requires"]
    row, = [r for r in teaching_rows(plan) if r.column == "assessment"]
    assert len(row.refs) == 3
    assert "recognize, explain" in "\n".join(weekly_outcomes(plan))
    assert first["id"] in "\n".join(occurrences(course, {plan["id"]}))
    detail = describe(demands[0].path[0])
    assert all(step["id"] in detail for step in (first, last))
    gaps = list(preparation_gaps(course, {plan["id"]}))
    recall, = [gap for gap in gaps if "recall" in gap]
    assert first["id"] in recall and last["id"] not in recall


def test_role_and_tool_boundaries(example):
    step = example["activity"]
    op, = step["operations"]
    check = example["quiz"]["checks"][0]
    plan = dict(id="PLAN-04", week=4, lecture=dict(activities=[step]), **{"quiz-questions": [check]})
    check["operations"][1]["tools"] = bound(op["practises"][-1], *operation_tools(op))
    check["kind"] = "Quiz"
    op["role"] = "introduce"
    op["introduces"] = op.pop("practises")
    level = op["introduces"][-1]
    course = analyze({4: plan})
    assert [e.role for e in course.events if e.item == level] == ["check", "introduce"]
    tested, = [d for d in course.demands if d.path[0].item in operation_tools(op)]
    assert tested.path[0].at["timing"] == "quiz-start"
    assert not tested.earlier
    step["actor"] = "staff"
    op["tools"] = bound(level, *operation_tools(op))
    assert "No practice mapped" in "\n".join(weekly_outcomes(plan))
    assert any(e.role == "demonstrate" and e.item in operation_tools(op) for e in scheduled_events(plan))
    step["actor"] = "student"
    op["role"] = "assume"
    op["requires"].extend(op.pop("introduces"))
    op["practises"] = []
    assert [e.role for e in scheduled_events(plan) if e.item == level
            and e.at["location"] == "lecture"] == ["assume"]
    assert set(entry_requirements([step])) == set(op["requires"])


def test_invalid_solution_objectives(example):
    check = example["quiz"]["checks"][0]
    first, last = check["operations"]
    registry = load_registry(HELPERS.parent)
    for change in [dict(knowledge=last["knowledge"] * 2), dict(competencies=["LVL@unknown"]),
                   dict(requires=last["assesses"]), dict(id=first["id"]),
                   dict(knowledge=[dict(item=operation_tools(last)[0], actions=["apply"])])]:
        with pytest.raises(ValueError):
            prepare_check(dict(check, operations=[first, dict(last, **change)]), registry)


def test_validation_uses_supplied_registry(example):
    from plans import validate_activity

    registry = load_registry(HELPERS.parent)
    activity = example["activity"].copy()
    del activity["support"]
    level = activity["operations"][0]["practises"][-1]
    registry["levels"].remove(level)
    with pytest.raises(ValueError, match="Unknown or conflicting operation references"):
        validate_activity(activity, False, "ACT@LAB-04//EX-03//probe", registry)


def test_checkpoint_operations_resolve_by_scoped_id():
    from labs import resolve

    course = HELPERS.parents[1]
    op = resolve(course, "OP@LAB-04//EX-03//CHECK:route-demo//match-event")
    check = resolve(course, "CHECK@LAB-04//EX-03//route-demo")
    assert op == next(step for step in check["operations"] if step["key"] == "match-event")


def test_route_demo_accepts_equivalent_methods_without_testing_tools():
    from render.render_scope import instructor_checkpoint

    exercise = export_nickel(HELPERS.parents[1] / "labs/lab-04/lab/lab.ncl")["exercises"]["EX-03"]
    route, = exercise["checkpoint"]["checks"]
    assert route["id"] == "CHECK@LAB-04//EX-03//route-demo"
    assert "changed-case" not in route
    explain, verify, match, diagnose = route["operations"]
    assert "loopback request succeeds" in explain["result"]
    assert "VM and laptop fail to connect" in explain["result"]
    assert "loopback and its assigned IP" in verify["result"]
    assert "direct response contains the expected poll ID" in verify["result"]
    assert "time, path and response status" in match["result"]
    assert "only the laptop fails" in diagnose["action"]
    assert "VM success rules out loopback-only publication" in diagnose["result"]
    assert diagnose["knowledge"][0]["actions"] == ["apply"]
    assert all(not operation_tools(op) for op in (explain, diagnose))
    assert "Accept other methods, tools and orders" in "\n".join(instructor_checkpoint(exercise))

    registry = load_registry(HELPERS.parent)
    targets = check_targets(route)
    assert all("tools" not in op and not operation_tools(op) for op in route["operations"])
    for tools in (dict(environment=[]), dict(environment=[registry["tools"]["browser"]])):
        verify["tools"] = tools
        prepare_check(route, registry)
        assert check_targets(route) == targets
        events = list(scheduled_events(dict(id="PLAN-04", checks=[route])))
        uses = [e for e in events if e.item.startswith("TOOL@")]
        assert {e.item for e in uses} == set(operation_tools(verify) + operation_tools(match))
        assert all(e.role == "mention" for e in uses)


@pytest.mark.parametrize("actor,role,expected,guidance", [
    ("staff", "introduce", "demonstrate", "unknown"),
    ("student", "assume", "assume", "unknown"),
    ("student", "guided", "practise", "guided"),
    ("student", "independent", "practise", "independent"),
    ("student", "practise", "practise", "unknown"),
])
def test_tool_roles(example, actor, role, expected, guidance):
    from render.render_tools import coverage, inventory

    step = example["activity"]
    step.update(actor=actor, support="Activity instructions")
    op, = step["operations"]
    curl, = operation_tools(op)
    docker = load_registry(HELPERS.parent)["tools"]["docker"]
    detail = dict(item=curl, scope="Retry", performance="procedure", source="guide", locator="step 2")
    op.update(role=role, tools=bound(op["practises"][-1], curl, docker, evidence=[detail]))
    if role == "assume":
        op["requires"].append(op["practises"].pop())
    if actor == "staff":
        op["introduces"] = op.pop("practises")
    assert operation_tools(op) == [docker, curl]
    plan = dict(id="PLAN-04", key="probe", week=4, lecture=dict(activities=[step]), activities=[])
    uses, _ = coverage(plan, {}, inventory())
    assert [(u.tool, u.category) for u in uses] == [
        (docker, "Mentioned"), (curl, {"demonstrate": "Demonstrated", "assume": "Assumed",
                                      "practise": "Practised"}[expected])]
    support, target = [e for e in scheduled_events(plan) if e.item in (docker, curl)]
    assert (support.item, support.role, support.scope) == (docker, "mention", "")
    assert (target.item, target.role, target.guidance) == (curl, expected, guidance)
    assert target.at["operation"] == op["id"]
    assert (target.scope, target.source, target.performance, target.support) == (
        "Retry", "guide · step 2", "procedure", "Activity instructions")


@pytest.mark.parametrize("quiz", [True, False])
def test_assessed_tool_occurrences(example, quiz):
    from course_coverage import check_rollups

    check = (example["quiz"] if quiz else example["exercise"]["checkpoint"])["checks"][0]
    registry = load_registry(HELPERS.parent)
    curl, docker = (registry["tools"][key] for key in ("curl", "docker"))
    check.update(guidance="independent")
    if quiz:
        check.update(kind="Quiz")
    plan = {"id": "PLAN-04", "quiz-questions" if quiz else "checks": [check]}
    first, last = check["operations"]
    level = last["assesses"][-1]
    first["assesses"].append(level)
    first["tools"] = bound(level, curl, docker, evidence=[
        dict(item=curl, support="URL", source="prompt", scope="Send")])
    del last["tools"]
    assert check_tools(check) == ([curl], not quiz)
    with pytest.raises(ValueError, match="tested-tools"):
        prepare_check({**check, "tested-tools": []}, registry)
    last["tools"] = bound(level, curl)
    assert check_tools(check) == ([curl], True)
    prepare_check(check, registry)
    events = [e for e in scheduled_events(plan) if e.item in (curl, docker)]
    assert [(e.item, e.role) for e in events] == [(docker, "mention"), (curl, "check"), (curl, "check")]
    assert all(e.guidance == "independent" for e in events)
    assert (events[1].scope, events[1].source, events[1].support) == ("Send", "prompt", "URL")
    _, root = check_rollups(events)
    assert [e.at["operation"] for e in root.occurrences] == [first["id"], last["id"]]
    assert check_tools(dict(operations=[dict(first, tools=dict(environment=[]))])) == ([], True)


def test_reject_invalid_tool_roles(example):
    op, = example["activity"]["operations"]
    check = example["exercise"]["checkpoint"]["checks"][0]
    registry = load_registry(HELPERS.parent)
    curl, = operation_tools(op)
    for tools in [dict(environment=[curl, curl]), dict(environment=[curl], optional=[curl]),
                  dict(environment=["TOOL@TOPIC:networking//missing"]), dict(environment=curl),
                  dict(environment=[], evidence=[dict(item=curl)]), dict(environment=[], typo=[])]:
        with pytest.raises(ValueError):
            validate_operation(dict(op, tools=tools), "student", "probe", registry)
        check["operations"][0]["tools"] = tools
        with pytest.raises(ValueError):
            prepare_check(check, registry)


def test_weekly_claim_does_not_duplicate_migrated_procedure(example):
    from course_coverage import weekly_events

    step = example["activity"]
    step.update(exercise="EX@LAB-04//EX-03", id="ACT@LAB-04//EX-03//probe")
    op, = step["operations"]
    curl, = operation_tools(op)
    detail = dict(item=curl, source="instructions", performance="procedure", scope="Retry")
    op["tools"] = bound(op["practises"][-1], curl, evidence=[detail])
    claim = dict(detail, role="practise", guidance="guided", evidence="planned")
    plan = dict(id="PLAN-04", week=4, activities=[step], exercises={step["exercise"]: {}})
    plan["practice-evidence"] = [claim, dict(claim, scope="Compare"), dict(claim, timing="week-end")]
    events = [e for e in weekly_events(plan) if e.item == curl]
    assert [(e.scope, e.at.get("operation"), e.at.get("timing")) for e in events] == [
        ("Retry", op["id"], None), ("Compare", None, None), ("Retry", None, "week-end")]
