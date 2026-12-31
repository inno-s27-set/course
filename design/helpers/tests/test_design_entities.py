"""Check course definitions with global IDs, local names and directory identities."""
import pytest

from plans import HELPERS, export_nickel


DESIGN = HELPERS.parent


@pytest.mark.parametrize("tag,expression,identity", [
    ("Plan", '(import "plans/plan/PLAN-01/plan.ncl") | (import "plans/plan.ncl")', {"key": "setup"}),
    ("Assumption", 'import "assumptions/asm/group-schedule.ncl"', {"id": "ASM:group-schedule"}),
    ("Constraint", 'import "constraints/con/ai-assistance.ncl"', {"id": "CON:ai-assistance"}),
    ("CourseDecision", 'import "course-decisions/cdr/allocate-lab-time.ncl"', {"id": "CDR:allocate-lab-time"}),
    ("PainPoint", 'import "pain-points/pp/debugging-information.ncl"', {"id": "PP:debugging-information"}),
    ("Risk", 'import "risks/risk/agent-file-access.ncl"', {"id": "RISK:agent-file-access"}),
    ("SuccessThreshold", 'import "threshold-of-success/tos/cohort-attainment.ncl"', {"id": "TOS:cohort-attainment"}),
    ("CoverageClaim", '(import "assumptions/coverage.ncl").inspect-container',
     {"item": "TOOL@TOPIC:containers/storage//docker-compose"}),
    ("WeeklyTarget", '(import "curriculum/competencies.ncl").targets.setup',
     {"name": "Reproduce a working environment"}),
    ("FinalCriterion", 'std.array.at 0 (import "curriculum/competencies.ncl").final',
     {"id": "investigation", "target": "workshop"}),
    ("WorkloadScenario", '(import "studies/ta-workload/scenarios.ncl").scenarios."Late rush"',
     {"last": {"due": [3, 8, 13, 16, 19, 21, 23, 25, 27]}}),
])
def test_design_entity(tmp_path, tag, expression, identity):
    probe = tmp_path / "entity.ncl"
    source = expression.replace('import "', f'import "{DESIGN}/')
    probe.write_text(source)
    record = export_nickel(probe)
    assert record["entity-type"] == tag
    assert identity.items() <= record.items()
    if tag == "Plan":
        assert record["inputs"]["assumed"]["background"][0]["entity-type"] == "CoverageClaim"
    probe.write_text(f"(({source}) & {{ entity-type = 'Wrong }}).entity-type")
    with pytest.raises(ValueError, match="Wrong"):
        export_nickel(probe)
