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


@pytest.mark.parametrize("reference", [
    'std.record.remove "entity-type" r.tools.git',
    'std.record.remove "entity-type" cmp',
    'std.record.remove "entity-type" level',
    'std.record.update "entity-type" \'IndicatorLevel cmp',
    'std.record.update "entity-type" \'Competency level',
    'std.record.update "entity-type" \'Topic r.tools.git',
    'std.record.update "entity-type" \'Principle r.concepts.composite-key',
    'std.record.update "key" "trace-behavior" cmp',
    'std.record.update "key" "psql" r.tools.git',
    'std.record.update "id" "TOOL@TOPIC:database//git" r.tools.git',
    'cmp & { kind = "concept" }',
    'level & { kind = "tool" }',
])
def test_coverage_requires_typed_registry_identity(tmp_path, reference):
    probe = tmp_path / "identity.ncl"
    probe.write_text(f'''
        let r = import "{DESIGN}/registry.ncl" in
        let cmp = r.competencies.run-known-revision in
        let level = cmp.indicators.connect-host.levels.basic in
        ({reference}) | (import "{DESIGN}/contracts.ncl").coverage-item
    ''')
    with pytest.raises(ValueError, match="identity.ncl"):
        export_nickel(probe)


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


def test_curriculum_records_before_and_after_projection(tmp_path):
    probe = tmp_path / "curriculum.ncl"
    probe.write_text(f'''
        let first = std.array.at 0 in
        let row = first (import "{HELPERS}/fixtures/knowledge.ncl") in
        let deps = (import "{DESIGN}/curriculum/competencies.ncl").prerequisites in
        let claim = (import "{DESIGN}/assumptions/coverage.ncl").inspect-container in
        let swp = first (import "{DESIGN}/curriculum/swp-evidence.ncl").defense in
        let plan = (import "{DESIGN}/plans/plan/PLAN-02/plan.ncl") | (import "{DESIGN}/plans/plan.ncl") in
        let practice = first plan.practice-evidence in
        {{
          metadata = [row.item.title, (first deps).item.key, (first (first deps).requires).item.kind,
                      claim.item.kind, swp.item.key, practice.item.key],
          targets = [row.item, (first deps).item, (first (first deps).requires).item,
                     claim.item, swp.item, practice.item],
          open = (first (std.array.at 2 deps).requires).item,
        }}
    ''')
    data = export_nickel(probe)
    assert data["metadata"] == ["Named volume", "verify-deployment", "concept", "tool",
                                "communicate-evidence", "communicate-evidence"]
    assert data["targets"] == [
        "CONCEPT@TOPIC:containers/storage//named-volume", "CMP:verify-deployment",
        "CONCEPT@TOPIC:integration//revision-identity", "TOOL@TOPIC:containers/storage//docker-compose",
        "CMP:communicate-evidence", "CMP:communicate-evidence",
    ]
    assert data["open"] == {"unresolved": "Follow calls from an entry point to the responsible operation"}


@pytest.mark.parametrize("expression", [
    '[{ item = unknown, scope = "Scope", source = "Source" }] | types.Assumptions',
    '[{ item = unknown, role = "practise", evidence = "planned" }] | c.evidence',
    '[{ item = r.tools.git, requires = [{ item = unknown, performance = "apply", '
    'source = "Source", reason = "Reason" }] }] | types.Prerequisites',
])
def test_unknown_curriculum_targets_fail(tmp_path, expression):
    probe = tmp_path / "unknown.ncl"
    probe.write_text(f'''
        let c = import "{DESIGN}/contracts.ncl" in
        let types = import "{DESIGN}/curriculum/coverage-types.ncl" in
        let r = import "{DESIGN}/registry.ncl" in
        let unknown = std.record.update "id" "TOOL@TOPIC:integration//missing" r.tools.git in
        {expression}
    ''')
    with pytest.raises(ValueError, match="unknown.ncl"):
        export_nickel(probe)
