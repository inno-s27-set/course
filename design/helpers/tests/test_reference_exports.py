"""Exercise metadata inside Nickel and the compact relationships passed to Python."""
import pytest

from course_coverage import scheduled_events
from plans import HELPERS, export_nickel


DESIGN = HELPERS.parent


def test_reference_metadata_and_export(tmp_path):
    probe = tmp_path / "metadata.ncl"
    probe.write_text(f'''
        let r = import "{DESIGN}/registry.ncl" in
        let c = import "{DESIGN}/contracts.ncl" in
        let level = r.competencies.run-known-revision.indicators.connect-host.levels.basic in
        let expected = {{
          knowledge.apply = [std.record.update "title" "Fake" r.concepts.composite-key],
          tools = [std.record.update "title" "Fake" r.tools.git],
          levels = [std.record.update "performance" "Fake" level],
        }} | c.learning-targets in
        let first = std.array.at 0 in
        {{
          title = (first expected.knowledge.apply).title,
          tool = (first expected.tools).title,
          performance = (first expected.levels).performance,
          competency-tool = (first (first expected.levels).tools).kind,
          definition = r.tools.git,
          ordinary = {{ id = "x", course-export = "ReferenceId" }},
          targets = expected,
        }}
    ''')
    data = export_nickel(probe)
    assert data["title"] == "Composite key"
    assert data["tool"] == data["definition"]["title"] == "Git"
    assert data["performance"].startswith("Use the supplied SSH destination")
    assert data["competency-tool"] == "tool"
    assert data["ordinary"] == {"id": "x", "course-export": "ReferenceId"}
    assert data["targets"] == {
        "knowledge": {"apply": ["CONCEPT@TOPIC:database//composite-key"]},
        "tools": ["TOOL@TOPIC:integration//git"],
        "levels": ["LVL@CMP:run-known-revision//connect-host/basic"],
    }


@pytest.mark.parametrize("field", [
    'tools = [std.record.update "kind" "concept" r.tools.git]',
    'knowledge.apply = [std.record.update "kind" "principle" r.concepts.composite-key]',
    'tools = [std.record.update "id" "TOOL@TOPIC:integration//unknown" r.tools.git]',
    'tools = [r.tools.git, r.tools.git & { alias = true }]',
    'levels = [level, level & { alias = true }]',
    'levels = [std.record.update "id" "LVL@CMP:run-known-revision//unknown/basic" level]',
])
def test_invalid_references(tmp_path, field):
    probe = tmp_path / "invalid.ncl"
    probe.write_text(f'''
        let r = import "{DESIGN}/registry.ncl" in
        let level = r.competencies.run-known-revision.indicators.connect-host.levels.basic in
        {{ {field} }} | (import "{DESIGN}/contracts.ncl").learning-targets
    ''')
    with pytest.raises(ValueError, match="invalid.ncl"):
        export_nickel(probe)


def test_plan_lab_and_coverage_keep_ids():
    plan = export_nickel(DESIGN / "plans/plan/PLAN-01/plan.ncl", DESIGN / "plans/plan.ncl")
    lab = export_nickel(HELPERS.parents[1] / "labs/lab-01/lab/lab.ncl")
    assert plan["lab"] == lab
    assert plan["outcomes"]["expected"]["tools"] == [
        "TOOL@TOPIC:shell//terminal-and-shell", "TOOL@TOPIC:devshell//nix",
        "TOOL@TOPIC:python//python-interpreter", "TOOL@TOPIC:integration//git",
    ]
    example = export_nickel(HELPERS / "fixtures/lab-07/lab/lab.ncl")
    activities = example["exercises"]["EX-03"]["activities"]
    for step in activities:
        step["exercise"] = "EX@LAB-07//EX-03"
    events = scheduled_events(dict(id="PLAN-07", week=7, activities=activities))
    assert [(event.item, event.role) for event in events if not event.item.startswith("TOOL@")] == [
        ("CONCEPT@TOPIC:database//composite-key", "assume"),
        ("LVL@CMP:inspect-stored-state//query-psql/basic", "practise"),
    ]
