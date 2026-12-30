"""Tool relationships follow the live catalogue and validated schedule."""
import pytest

from plans import (HELPERS, load_plans, load_registry, operation_tools, scheduled,
                   scheduled_checks, tool_claims, validate_operation_tools)
from render.render_tools import render

ACTIVATE = "LVL@CMP:run-known-revision//activate-shell/basic"
COMPARE = "LVL@CMP:inspect-stored-state//compare-rows/intermediate"


def test_same_interface_preserves_both_demands():
    higher = ACTIVATE.replace("/basic", "/intermediate")
    claims = list(tool_claims(dict(requires=[ACTIVATE], practises=[higher])))
    assert claims == [
        (relationship, level, "level", (tool,))
        for relationship, level in (("requires", ACTIVATE), ("practises", higher))
        for tool in ("TOOL@TOPIC:shell//terminal-and-shell", "TOOL@TOPIC:devshell//nix")
    ]


def test_legacy_binding_cannot_override_level_tools():
    registry = load_registry(HELPERS.parent)
    nix = registry["tools"]["nix"]
    shell = registry["tools"]["terminal-and-shell"]
    binding = dict(level=ACTIVATE, choices=[nix])
    op = dict(id="activate", practises=[ACTIVATE], tools=dict(environment=[], bindings=[binding]))
    validate_operation_tools(op, registry)
    assert [c.choices for c in tool_claims(op, registry)] == [(shell,), (nix,)]
    for choices in ([], [registry["tools"]["psql"]], [shell, nix]):
        binding["choices"] = choices
        with pytest.raises(ValueError, match="Invalid tool binding"):
            validate_operation_tools(op, registry)


def test_live_procedures_and_partial_performances():
    ops = {op["id"]: op for plan in load_plans().values()
           for step in scheduled(plan) + scheduled_checks(plan) for op in step.get("operations", [])}

    def claims(name):
        op, = [op for key, op in ops.items() if key.endswith("//" + name)]
        return list(tool_claims(op))

    assert claims("recover")[0].level == ACTIVATE
    assert claims("match-control-event")[0].choices[0].endswith("//openobserve")
    assert claims("adapt-lookup")[0].level == COMPARE
    assert claims("adapt-lookup")[0].kind == "example"
    saved, = claims("compare-choices")
    assert (saved.relationship, saved.kind, saved.choices) == ("assesses", "supplied or saved", ())
    for name in ("shell-versus-host", "connect-and-compare-checkout", "capture-switch",
                 "locate-handler", "save-choices", "apply-mount-patch", "advance-checkout"):
        assert claims(name) == []


def test_alternatives_and_invalid_bindings():
    registry = load_registry(HELPERS.parent)
    clients = [registry["tools"][key] for key in ("psql", "pgadmin")]
    binding = dict(level=COMPARE, choices=clients)
    op = dict(id="query", action="Query.", result="Rows.", role="guided", requires=[],
              practises=[COMPARE], tools=dict(environment=[], bindings=[binding]))
    validate_operation_tools(op, registry)
    assert not operation_tools(op)
    plan = dict(key="query", id="PLAN-01", week=1, activities=[dict(id="inspect", operations=[op])],
                checks=[], lecture={"mentioned-tools": [], "demonstrated-tools": []})
    page = render({"query": plan}, {})
    assert "one of · psql, pgAdmin" in page
    assert "| 1 | — | — | — | — |" in page
    for level, choices in [(ACTIVATE, []), ("CMP:inspect-stored-state", clients),
                           (COMPARE, clients * 2), (COMPARE, ["unknown"])]:
        op["tools"]["bindings"] = [dict(level=level, choices=choices)]
        with pytest.raises(ValueError):
            validate_operation_tools(op, registry)
