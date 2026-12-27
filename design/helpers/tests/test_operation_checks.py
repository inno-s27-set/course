"""Exercise the Nickel export boundary before the renderer migration."""
import pytest

from plans import HELPERS, export_nickel


FIXTURE = HELPERS / "fixtures/operation-checks.ncl"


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
    assert not {"software-need", "no-software", "operation", "operation-order"} & route.keys()
    assert [op["key"] for op in route["operations"]] == ["send", "match"]
    step = route["operations"][1]
    assert step["id"] == "OP@LAB-04//EX-03//CHECK:route//match"
    assert event["operations"][1]["id"] == "OP@LAB-04//EX-03//CHECK:event//match"
    probe, paper = data["standalone"]["checks"]
    assert probe["software-need"] and paper["no-software"]
    assert probe["operations"][0]["id"] == "OP@PLAN-04//CHECK:probe//send"
    activity, = data["activity"]["operations"]
    for field in ("knowledge", "competencies", "requires", "tools"):
        assert activity[field] == step[field]
    assert step["knowledge"][0]["item"] == "CONCEPT@TOPIC:networking//published-port"
    assert step["knowledge"][1]["item"].startswith("PRIN@")
    assert step["competencies"] == ["LVL@CMP:trace-behavior//match-events/basic"]
    assert step["requires"] == ["CONCEPT@TOPIC:networking//loopback-address"]
    assert step["tools"] == ["TOOL@TOPIC:networking//curl"]


@pytest.mark.parametrize("kind", ["Demonstration", "WrittenResponse", "OralExplanation",
                                  "ArtifactInspection", "Quiz"])
def test_formats(tmp_path, kind):
    data = export_variant(tmp_path, "'Demonstration", "'" + kind)
    assert data["exercise"]["checkpoint"]["checks"][0]["kind"] == kind


@pytest.mark.parametrize(("old", "new"), [
    ("'Demonstration", "'Draft"),
    ('scope = "LAB-04//EX-03"', 'scope = "PLAN-04"'),
    ('c.scoped-check-definitions "PLAN-04"', 'c.check-definitions'),
    ('c.scoped-check-definitions "PLAN-04"', 'c.scoped-check-definitions "LAB-04//EX-03"'),
    ('id = "match"', 'id = "OP@PLAN-04//CHECK:probe//match"'),
    ('r.concepts.published-port', '{ id = "CONCEPT@TOPIC:networking//missing" }'),
    ('r.tools.curl', '{ id = "TOOL@TOPIC:networking//missing" }'),
    ('r.concepts.loopback-address', '{ id = "CMP:missing" }'),
    ('r.competencies.trace-behavior.indicators.match-events.levels.basic',
     '{ id = "LVL@CMP:trace-behavior//missing/basic" }'),
    ('step & { id = "match"', '(std.record.update "action" "First.\\nSecond." step) & { id = "match"'),
    ('step & { id = "match"',
     '{ action = "Try", result = "Done", tools = [{ id = "TOOL@TOPIC:networking//missing" }], id = "match"'),
    ('expected = "Establish', 'unexpected = "Establish'),
    ('guidance = "unknown",', ''),
    ('hint =', 'software-need ='),
    ('hint =', 'no-software ='),
    ('probe = question & {', 'probe = question & { no-software = "Paper",'),
    ('["route", "event"]', '["route"]'),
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
    ('step & { id = "match"', '(std.record.update "competencies" [r.tools.curl] step) & { id = "match"'),
    ('step & { id = "match"', '(std.record.update "requires" [r.tools.curl] step) & { id = "match"'),
    ('step & { id = "match"', '(std.record.update "knowledge" (step.knowledge @ step.knowledge) step) & { id = "match"'),
])
def test_invalid_contracts(tmp_path, old, new):
    with pytest.raises(ValueError):
        export_variant(tmp_path, old, new)


@pytest.mark.parametrize("owner", ["LAB-04", "QUIZ-04"])
def test_standalone_owner(tmp_path, owner):
    data = export_variant(tmp_path, '"PLAN-04"', f'"{owner}"')
    probe, paper = data["standalone"]["checks"]
    assert probe["operations"][0]["id"] == f"OP@{owner}//CHECK:probe//send"
    assert paper["operations"][0]["id"] == f"OP@{owner}//CHECK:paper//send"


def test_lab_schedule_qualifies_exercise_checks(tmp_path):
    data = export_variant(tmp_path, 'scope = "LAB-04//EX-03",', '')
    route = data["exercise"]["checkpoint"]["checks"][0]
    assert route["id"] == "route"
    assert route["operations"][0]["id"] == "send"

    lab = tmp_path / "lab.ncl"
    lab.write_text(f'''{{
      id = "LAB-05",
      minutes = 10,
      environment = "Local",
      stack = [],
      exercises.EX-02 = (import "variant.ncl").exercise,
    }} | (import "{HELPERS.parent}/labs/lab.ncl")''')
    scheduled = export_nickel(lab)["exercises"]["EX-02"]
    assert scheduled["capabilities"] == data["exercise"]["capabilities"]
    route = scheduled["checkpoint"]["checks"][0]
    assert route["id"] == "CHECK@LAB-05//EX-02//route"
    assert route["operations"][0]["id"] == "OP@LAB-05//EX-02//CHECK:route//send"
