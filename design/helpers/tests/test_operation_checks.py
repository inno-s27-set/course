"""Verify ordered exercise and quiz solutions at the Nickel export boundary."""
import pytest

from plans import HELPERS, export_nickel


FIXTURE = HELPERS / "fixtures/operation-checks.ncl"
LEARNING_SOURCE = '(std.record.remove "assesses" step)'


def export_variant(tmp_path, old, new):
    source = FIXTURE.read_text().replace("../../", f"{HELPERS.parent}/")
    assert old in source
    path = tmp_path / "variant.ncl"
    path.write_text(source.replace(old, new, 1))
    return export_nickel(path)


def test_ordered_solution_and_software_ownership():
    data = export_nickel(FIXTURE)
    assert data["exercise"]["capabilities"] == {"request-log": "Record a request ID."}
    route, event = data["exercise"]["checkpoint"]["checks"]
    assert [route["key"], event["key"]] == ["route", "event"]
    assert route["id"] == "CHECK@LAB-04//EX-03//route"
    assert "\n" in route["prompt"] and route["guidance"] == "unknown"
    assert all(route[field] for field in ("expected", "ta-instructions", "hint", "limitations"))
    assert not {"software-need", "no-software", "operation", "operations-order"} & route.keys()
    assert [op["key"] for op in route["operations"]] == ["send", "match"]
    step = route["operations"][1]
    assert step["id"] == "OP@LAB-04//EX-03//CHECK:route//match"
    assert event["operations"][1]["id"] == "OP@LAB-04//EX-03//CHECK:event//match"
    probe, paper = data["quiz"]["checks"]
    assert probe["software-need"] and paper["no-software"]
    assert probe["operations"][0]["id"] == "OP@QUIZ-04//CHECK:probe//send"
    activity, = data["activity"]["operations"]
    for field in ("knowledge", "requires", "tools"):
        assert activity[field] == step[field]
    assert step["knowledge"][0]["item"] == "CONCEPT@TOPIC:networking//published-port"
    assert step["knowledge"][1]["item"].startswith("PRIN@")
    assert step["assesses"] == activity["practises"]
    assert step["assesses"][-1:] == ["LVL@CMP:trace-behavior//match-events/basic"]
    assert step["requires"] == ["CONCEPT@TOPIC:networking//loopback-address"]
    assert step["tools"]["supporting"] == ["TOOL@TOPIC:networking//curl"]


@pytest.mark.parametrize("kind", ["Demonstration", "WrittenResponse", "OralExplanation",
                                  "ArtifactInspection", "Quiz"])
def test_formats(tmp_path, kind):
    data = export_variant(tmp_path, "'Demonstration", "'" + kind)
    assert data["exercise"]["checkpoint"]["checks"][0]["kind"] == kind


@pytest.mark.parametrize(("old", "new"), [
    ("'Demonstration", "'Draft"),
    ('scope = "LAB-04//EX-03"', 'scope = "PLAN-04"'),
    ("'Demonstration", '"Demonstration"'),
    ('hint =', 'assesses = [], hint ='),
    ('hint =', 'tested-tools = [], hint ='),
    ('hint =', 'items = [], hint ='),
    ('hint =', 'knowledge = [], hint ='),
    ('hint =', 'changed-case = true, hint ='),
    ('hint =', 'evidence = "Old", hint ='),
    ('hint =', 'limit = "Old", hint ='),
    ('hint =', 'support = "Old", hint ='),
    ('"match" = step,', '"match" = std.record.update "knowledge" { "CONCEPT@TOPIC:networking//published-port" = ["apply"] } step,'),
    (LEARNING_SOURCE, f'(std.record.update "knowledge" {{}} {LEARNING_SOURCE})'),
    ('practises = step.assesses', 'id = "OP@PLAN-04//CHECK:probe//match", practises = step.assesses'),
    ('r.concepts.published-port', '{ id = "CONCEPT@TOPIC:networking//missing" }'),
    ('r.tools.curl', '{ id = "TOOL@TOPIC:networking//missing" }'),
    ('r.concepts.loopback-address', '{ id = "CMP:missing" }'),
    ('r.competencies.trace-behavior.indicators.match-events.levels.basic',
     '{ id = "LVL@CMP:trace-behavior//missing/basic" }'),
    (LEARNING_SOURCE, f'(std.record.update "action" "First.\\nSecond." {LEARNING_SOURCE})'),
    (LEARNING_SOURCE, f'(std.record.update "tools" [r.tools.curl] {LEARNING_SOURCE})'),
    ('expected = "Establish', 'unexpected = "Establish'),
    ('guidance = "unknown",', ''),
    ('hint =', 'software-need ='),
    ('hint =', 'no-software ='),
    ('probe = sample & {', 'probe = sample & { no-software = "Paper",'),
    ('["route", "event"]', '["route"]'),
    ('checks-order = ["probe", "paper"],', ''),
    ('week = 3,', ''),
    ('week = 3,', 'week = "3",'),
    ('expected = "Establish that the laptop reached the server and identify the matching event."', 'expected = 1'),
    ('["send", "match"]', '[]'),
    ('["send", "match"]', '["match"]'),
    ('["send", "match"]', '["send", "send"]'),
    ('["send", "match"]', '["send", "other"]'),
    ('r.principles.loopback-only-publication', 'r.concepts.published-port & { note = "alias" }'),
    ('r.principles.loopback-only-publication', 'r.principles.missing'),
    ('r.concepts.published-port', 'r.tools.curl'),
    ('r.concepts.published-port', '"CONCEPT@TOPIC:networking//missing"'),
    ('["recognize", "explain"]', '[]'),
    ('["recognize", "explain"]', '["recall", "recall"]'),
    ('["recognize", "explain"]', '["guess"]'),
    ('[r.tools.curl]', '[r.tools.curl, r.tools.curl & { note = "alias" }]'),
    ('[r.tools.curl]', '["TOOL@TOPIC:networking//missing"]'),
    ('[r.tools.curl]', '[r.concepts.published-port]'),
    ('[r.concepts.loopback-address]', '[r.tools.curl]'),
    ('[r.concepts.loopback-address]', '[r.concepts.published-port]'),
    ('indicators.match-events.levels.basic', 'indicators.match-events'),
    (LEARNING_SOURCE, f'(std.record.update "competencies" [r.tools.curl] {LEARNING_SOURCE})'),
    (LEARNING_SOURCE, f'(std.record.update "requires" [r.tools.curl] {LEARNING_SOURCE})'),
    (LEARNING_SOURCE, f'(std.record.update "knowledge" (step.knowledge @ step.knowledge) {LEARNING_SOURCE})'),
])
def test_invalid_contracts(tmp_path, old, new):
    with pytest.raises(ValueError):
        export_variant(tmp_path, old, new)


def test_lab_schedule_qualifies_exercise_checks(tmp_path):
    data = export_variant(tmp_path, 'scope = "LAB-04//EX-03",', '')
    route = data["exercise"]["checkpoint"]["checks"][0]
    assert route["id"] == "route"
    assert route["operations"][0]["id"] == "send"

    lab = tmp_path / "lab-05/lab/lab.ncl"
    lab.parent.mkdir(parents=True)
    lab.write_text(f'''{{
      intro = "Which route answered?",
      minutes = 10,
      environment = "Local",
      stack = [],
      exercises.EX-02 = (import "../../variant.ncl").exercise,
    }} | (import "{HELPERS.parent}/labs/lab.ncl")''')
    scheduled = export_nickel(lab)["exercises"]["EX-02"]
    assert scheduled["capabilities"] == data["exercise"]["capabilities"]
    route = scheduled["checkpoint"]["checks"][0]
    assert route["id"] == "CHECK@LAB-05//EX-02//route"
    assert route["operations"][0]["id"] == "OP@LAB-05//EX-02//CHECK:route//send"


@pytest.mark.parametrize("field", ["check", "checks", "checkpoint", "checks-order", "check-order", "check-by-id", "quiz-questions"])
@pytest.mark.parametrize("owner", ["plans/plan", "labs/lab"])
def test_only_exercises_and_quizzes_define_checks(tmp_path, owner, field):
    path = tmp_path / "owner.ncl"
    if owner == "plans/plan":
        body = 'quiz = "QUIZ-04", candidates = ["EX@LAB-04//EX-03"]'
    else:
        body = f'''intro = "Which route answered?", minutes = 10, environment = "Local", stack = [],
                   exercises.EX-03 = (import "{FIXTURE}").exercise'''
    contract = HELPERS.parent / f"{owner}.ncl"
    path.write_text("{" + body + "}")
    export_nickel(path, contract)
    path.write_text("{" + body + ", " + field + " = []}")
    with pytest.raises(ValueError):
        export_nickel(path, contract)


@pytest.mark.parametrize("owner", ["LAB-04//EX-03", "QUIZ-04"])
def test_scoped_check_references(tmp_path, owner):
    source = tmp_path / "reference.ncl"
    ref = f"CHECK@{owner}//probe"
    source.write_text(f'"{ref}" | (import "{HELPERS.parent}/contracts.ncl").check-ref')
    assert export_nickel(source) == ref


@pytest.mark.parametrize("field", [
    'kind = "Quiz"', 'assesses = []', 'items = []', 'knowledge = {}', 'support = "Given"',
    'limit = "Old"', 'evidence = "Old"', 'changed-case = true', 'tested-tools = []',
])
def test_quiz_rejects_obsolete_fields(tmp_path, field):
    with pytest.raises(ValueError):
        export_variant(tmp_path, "probe = sample & {", "probe = sample & { " + field + ",")


def test_classified_operation_tools(tmp_path):
    data = export_variant(tmp_path, "tools.supporting = [r.tools.curl]", """tools = {
      supporting = [r.tools.docker],
      targeted = [r.tools.curl],
      details = [{ item = r.tools.curl, performance = "procedure", scope = "Retry the request.",
                   source = "guide", locator = "retry", support = "Given URL" }],
    }""")
    tools = data["activity"]["operations"][0]["tools"]
    assert tools == data["quiz"]["checks"][0]["operations"][1]["tools"]
    assert tools == data["exercise"]["checkpoint"]["checks"][0]["operations"][1]["tools"]
    assert tools["targeted"] == [tools["details"][0]["item"]] == ["TOOL@TOPIC:networking//curl"]
    assert tools["supporting"][0].endswith("//docker")


@pytest.mark.parametrize("fields", [
    'supporting = [{ id = "TOOL@TOPIC:networking//missing" }]',
    'targeted = [r.tools.curl, r.tools.curl & { note = "alias" }]',
    'supporting = [r.tools.curl], targeted = [r.tools.curl]',
    'targeted = [], details = [{ item = r.tools.curl }]',
    'targeted = [r.tools.curl], details = [{ item = r.tools.curl }, { item = r.tools.curl }]',
    'targeted = [r.tools.curl.id]',
    'targeted = [], other = []',
    '',
])
def test_invalid_classified_tools(tmp_path, fields):
    with pytest.raises(ValueError):
        export_variant(tmp_path, "tools.supporting = [r.tools.curl]", "tools = { " + fields + " }")
