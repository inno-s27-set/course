"""Validate both operation contexts and compare the two evidence collectors."""
import json

import pytest

from course_coverage import scheduled_events
from plans import (HELPERS, check_targets, entry_requirements, export_nickel, load_registry,
                   prepare_check, validate_operation)
from render.render_prerequisites import trace

DESIGN = HELPERS.parent
ROWS = "LVL@CMP:inspect-stored-state//compare-rows/"
BASIC, NEXT = ROWS + "basic", ROWS + "intermediate"
CHECK = "CHECK@LAB-07//EX-01//compare"


@pytest.fixture(scope="module")
def registry():
    return load_registry(DESIGN)


def operation(learning, fields):
    common = dict(action="Compare.", result="Rows differ.")
    if learning:
        return dict(common, id="compare", role="guided", **fields)
    return dict(common, key="match", id="OP@LAB-07//EX-01//CHECK:compare//match", **fields)


def check(op):
    return dict(id=CHECK, kind="Demonstration", prompt="Compare.", expected="Different.",
                guidance="independent", operations=[op])


def validate(op, learning, registry, strict):
    if learning:
        validate_operation(op, "student", "compare", registry, allow_legacy=not strict)
    else:
        prepare_check(check(op), registry, allow_legacy=not strict)


def nickel(tmp_path, learning, fields):
    contract = "learning-operation" if learning else "assessment-operation"
    role = 'role = "guided",' if learning else ""
    values = {BASIC: "rows.basic", NEXT: "rows.intermediate"}
    lists = ", ".join(f"{key} = [{', '.join(values[v] for v in refs)}]" for key, refs in fields.items())
    path = tmp_path / "operation.ncl"
    path.write_text(f'''let r = import "{DESIGN}/registry.ncl" in
        let rows = r.competencies.inspect-stored-state.indicators.compare-rows.levels in
        {{ id = "compare", action = "Compare.", result = "Rows differ.", {role} {lists} }}
        | (import "{DESIGN}/contracts.ncl").{contract}''')
    return export_nickel(path)


@pytest.mark.parametrize("learning", [True, False])
@pytest.mark.parametrize("case", ["missing", "omitted", "duplicate", "conflict", "mixed",
                                  "wrong", "wrong-empty"])
def test_invalid_relationships(tmp_path, registry, learning, case):
    target = "practises" if learning else "assesses"
    wrong = "assesses" if learning else "introduces"
    valid = {"requires": [], target: [BASIC]}
    fields = {
        "missing": {"requires": []},
        "omitted": {target: [BASIC]},
        "duplicate": {**valid, target: [BASIC, BASIC]},
        "conflict": {**valid, "requires": [BASIC]},
        "mixed": {**valid, "competencies": [NEXT]},
        "wrong": {"requires": [], wrong: [BASIC]},
        "wrong-empty": {**valid, wrong: []},
    }[case]
    with pytest.raises(ValueError):
        nickel(tmp_path, learning, fields)
    for strict in (True, False):
        with pytest.raises(ValueError):
            validate(operation(learning, fields), learning, registry, strict)


@pytest.mark.parametrize("fields", [
    dict(introduces=[BASIC]), dict(requires=[], introduces=[], practises=[]),
    dict(requires=[], introduces=[BASIC], practises=[BASIC]),
    dict(requires=[], introduces=[BASIC], competencies=[NEXT]),
])
def test_invalid_introductions(tmp_path, registry, fields):
    with pytest.raises(ValueError):
        nickel(tmp_path, True, fields)
    with pytest.raises(ValueError):
        validate(operation(True, fields), True, registry, False)


@pytest.mark.parametrize("learning,fields", [
    (True, dict(requires=[], introduces=[BASIC], practises=[NEXT])),
    (True, dict(requires=[BASIC], practises=[NEXT])),
    (True, dict(requires=[], introduces=[BASIC])),
    (False, dict(requires=[BASIC], assesses=[NEXT])),
])
def test_distinct_levels(tmp_path, registry, learning, fields):
    exported = nickel(tmp_path, learning, fields)
    assert fields.items() <= exported.items()
    validate(operation(learning, fields), learning, registry, True)


@pytest.mark.parametrize("role", ["assume", "introduce", "guided", "independent", "practise"])
def test_evidence_parity(tmp_path, registry, role):
    def evidence(explicit):
        target = {"assume": "requires", "introduce": "introduces"}.get(role, "practises")
        fields = {"requires": [], target: [BASIC]} if explicit else {"competencies": [BASIC]}
        # Fold a legacy prerequisite-only step into the demonstration that uses it.
        if role == "assume":
            fields = dict(requires=[BASIC], introduces=[NEXT]) if explicit else fields
        op = dict(operation(True, fields), role=role)
        validate(op, True, registry, explicit)
        step = dict(id="rows", operations=[op])
        if role == "assume" and not explicit:
            demo = dict(operation(True, dict(competencies=[NEXT])), role="introduce", id="model")
            validate(demo, True, registry, False)
            step["operations"].append(demo)
        solution = operation(False, {"requires": [BASIC], "assesses" if explicit else "competencies": [NEXT]})
        validate(solution, False, registry, explicit)
        question = check(solution)
        plan = dict(id="PLAN-07", week=7, lecture=dict(activities=[step]), checks=[question])
        events = [(e.item, e.role, e.guidance) for e in scheduled_events(plan)]
        spec = dict(lecture=plan["lecture"], lab=dict(exercises=dict(rows=dict(
            id="EX@LAB-07//EX-01", checkpoint=dict(checks=[question])))))
        (tmp_path / "weeks.json").write_text(json.dumps([dict(id=plan["id"], spec=spec)]))
        source = tmp_path / "index.ncl"
        source.write_text(f'(import "{DESIGN}/curriculum/knowledge-index.ncl") [] (import "weeks.json")')
        levels = export_nickel(source)["levels"]
        assert levels[NEXT]["checks"][0]["guidance"] == "independent"
        assert levels[BASIC]["requires"][-1]["source"] == CHECK
        assert any(use.source == CHECK for _, use, _, _ in trace({7: plan}, {}))
        if role == "assume":
            # Instruction moved to the combined operation. Its evidence must otherwise match.
            intro, = levels[NEXT]["introduces"]
            assert intro.pop("operation") == ("compare" if explicit else "model")
        return events, entry_requirements([step]), check_targets(question), levels

    assert evidence(True) == evidence(False)


@pytest.mark.parametrize("learning", [True, False])
@pytest.mark.parametrize("fields", [{}, {"requires": [BASIC]}])
def test_strict_contracts_require_a_target(tmp_path, registry, learning, fields):
    with pytest.raises(ValueError):
        nickel(tmp_path, learning, fields)
    with pytest.raises(ValueError):
        validate(operation(learning, fields), learning, registry, True)


def test_empty_targets(tmp_path, registry):
    support = nickel(tmp_path, True, dict(requires=[], practises=[]))
    validate(support, True, registry, True)
    fields = dict(requires=[], assesses=[])
    with pytest.raises(ValueError):
        nickel(tmp_path, False, fields)
    for strict in (True, False):
        with pytest.raises(ValueError):
            validate(operation(False, fields), False, registry, strict)


def test_parent_selects_relationships(tmp_path, registry):
    path = tmp_path / "parents.ncl"
    fixture = (HELPERS / "fixtures/operation-checks.ncl").read_text()
    source = fixture.replace("../../", f"{DESIGN}/").replace("  competencies =", "  assesses =")
    source = source.replace("assesses = [r.competencies",
                            "assesses = [r.concepts.published-port, r.principles.loopback-only-publication, r.competencies")
    source = source.replace("tools = [r.tools.curl]", "tools.targeted = [r.tools.curl]")
    source = source.replace('send = { action', '''send = {
        requires = [], assesses = step.assesses, action''').replace(
        'step & { id = "match"', '(std.record.remove "assesses" step) & { practises = step.assesses, id = "match"')
    path.write_text(source)
    data = export_nickel(path)
    op, = data["activity"]["operations"]
    question = data["exercise"]["checkpoint"]["checks"][0]
    validate(op, True, registry, True)
    prepare_check(question, registry, allow_legacy=False)
    items, levels = check_targets(question)
    assert items + levels == op["practises"]
    assert question["operations"][1]["knowledge"] == op["knowledge"]
    for invalid in (source.replace("practises =", "assesses ="),
                    source.replace("requires = [], assesses =", "requires = [], introduces ="),
                    source.replace("requires = [], assesses =", "assesses ="),
                    source.replace("practises =", "kind = 'Learning, practises =")):
        path.write_text(invalid)
        with pytest.raises(ValueError):
            export_nickel(path)


@pytest.mark.parametrize("change", [
    'introduces = []', 'practises = []', 'assesses = []', 'observations = []',
    'observations = [" "]', 'role = "assume"', 'role = "guided"', 'actor = "student"',
    'requires = [r.concepts.named-volume]', 'knowledge = [{ item = r.concepts.published-port, actions = ["apply"] }]',
])
def test_demonstration_restrictions(tmp_path, registry, change):
    path = tmp_path / "staff.ncl"
    fields = dict(role='"introduce"', requires='[]', introduces='[r.concepts.named-volume]')
    key, value = change.split(" = ", 1)
    fields[key] = value
    body = ", ".join(f"{k} = {v}" for k, v in fields.items())
    path.write_text(f'''let r = import "{DESIGN}/registry.ncl" in
        {{ id = "model", action = "Trace.", result = "Diagram.", {body} }}
        | (import "{DESIGN}/contracts.ncl").demonstration''')
    with pytest.raises(ValueError):
        export_nickel(path)
    volume = registry["concepts"]["named-volume"]
    op = dict(operation(True, dict(requires=[], introduces=[volume])), role="introduce")
    if key == "knowledge":
        op[key] = [dict(item=registry["concepts"]["published-port"], actions=["apply"])]
    elif key == "requires":
        op[key] = [volume]
    else:
        op[key] = json.loads(value)
    with pytest.raises(ValueError):
        validate_operation(op, "staff", "model", registry, allow_legacy=False)


def test_exposure_prediction_and_support(tmp_path, registry):
    path = tmp_path / "activities.ncl"
    source = f'''let c = import "{DESIGN}/contracts.ncl" in
      let r = import "{DESIGN}/registry.ncl" in
      let volume = r.concepts.named-volume in
      let reuse = r.principles.replacement-reuses-mounted-data in
      let base = {{ minutes = 5, task = "Trace.", support = "Diagram." }} in
      [
        (base & {{ id = "model", actor = "staff", operations = [{{
          id = "show", action = "Trace.", result = "Diagram.", role = "introduce",
          requires = [], introduces = [volume], observations = ["The volume survives."],
          knowledge = [{{ item = volume, actions = ["explain"] }}],
        }}] }}) | c.activity,
        (base & {{ id = "predict", actor = "student", operations = [
          {{ id = "locate", action = "Locate.", result = "Found.", role = "assume",
             requires = [volume], practises = [], tools.targeted = [r.tools.docker] }},
          {{ id = "mark", action = "Mark.", result = "Marked.", role = "guided",
             requires = [volume], practises = [reuse],
             knowledge = [{{ item = reuse, actions = ["apply"] }}] }},
        ] }}) | c.activity,
      ]'''
    path.write_text(source)
    steps = export_nickel(path)
    for step in steps:
        for op in step["operations"]:
            validate_operation(op, step["actor"], step["id"], registry, allow_legacy=False)
    volume = registry["concepts"]["named-volume"]
    reuse = registry["principles"]["replacement-reuses-mounted-data"]
    plan = dict(id="PLAN-03", week=3, lecture=dict(activities=steps))
    assert [(e.item, e.role, e.actions) for e in scheduled_events(plan)] == [
        (volume, "introduce", ()), (registry["tools"]["docker"], "assume", ()),
        (volume, "assume", ()), (volume, "assume", ()), (reuse, "practise", ("apply",))]
    assert [(item, status) for item, _, status, _ in trace({3: plan}, {})] == [(volume, "Covered")] * 2
    index = tmp_path / "index.ncl"
    index.write_text(f'''(import "{DESIGN}/curriculum/knowledge-index.ncl") []
        [{{ id = "PLAN-03", spec.lecture.activities = import "activities.ncl" }}]''')
    terms = export_nickel(index)["by-id"]
    assert terms[volume]["introduces"][0]["actor"] == "staff"
    assert terms[volume]["introduces"][0]["actions"] == []
    assert not terms[volume]["practises"] and len(terms[volume]["requires"]) == 2
    assert terms[reuse]["practises"][0]["actions"] == ["apply"]
    for invalid in (source.replace('actor = "student"', 'actor = "staff"'),
                    source.replace('actor = "staff"', 'actor = "student"'),
                    source.replace('practises = [],', '').replace('role = "assume"', 'role = "guided"')):
        path.write_text(invalid)
        with pytest.raises(ValueError):
            export_nickel(path)


def test_broad_quiz_solution(tmp_path, registry):
    path = tmp_path / "quiz.ncl"
    fixture = (HELPERS / "fixtures/operation-checks.ncl").read_text().replace("../../", f"{DESIGN}/")
    path.write_text(fixture.replace('send = { action', '''send = {
        requires = [r.concepts.named-volume], assesses = [r.competencies.trace-behavior],
        knowledge = [{ item = r.concepts.named-volume, actions = ["recall"] }], action''')
        .replace('["send", "match"]', '["send"]').replace('    "match" = step,', ''))
    quiz = export_nickel(path)["quiz"]["checks"][0]
    prepare_check(quiz, registry, allow_legacy=False)
    assert check_targets(quiz) == ([quiz["competency"]], None)
    plan = dict(id="PLAN-04", week=4, **{"quiz-questions": [quiz]})
    demand, sample = scheduled_events(plan)
    assert demand.actions == ("recall",) and demand.role == "assume"
    assert sample.item == quiz["competency"] and sample.performance == "apply"
    assert sample.actions == () and sample.role == "check"
    assert next(trace({4: plan}, {}))[0] == demand.item

    # A principle-only solution cannot inherit a competency or actions from sampling.
    rule = registry["principles"]["replacement-reuses-mounted-data"]
    quiz["operations"][0]["assesses"] = [rule]
    prepare_check(quiz, registry, allow_legacy=False)
    demand, sample = scheduled_events(plan)
    assert sample.item == rule and sample.actions == () and sample.performance == "unknown"
    (tmp_path / "weeks.json").write_text(json.dumps([dict(id=plan["id"], spec=plan)]))
    index = tmp_path / "index.ncl"
    index.write_text(f'(import "{DESIGN}/curriculum/knowledge-index.ncl") [] (import "weeks.json")')
    knowledge = export_nickel(index)
    assert not knowledge["levels"]
    assert knowledge["by-id"][demand.item]["requires"][0]["actions"] == ["recall"]
    assert not knowledge["by-id"][demand.item]["checks"]
    assert knowledge["by-id"][rule]["checks"][0]["timing"] == "quiz-start"
