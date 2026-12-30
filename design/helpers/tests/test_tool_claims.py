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

    def demands(name):
        return [(c.relationship, c.level.split("//")[-1], [t.split("//")[-1] for t in c.choices])
                for c in claims(name)]

    assert claims("recover")[0].level == ACTIVATE
    assert claims("match-control-event")[0].choices[0].endswith("//openobserve")
    assert demands("docker-version") == [
        ("requires", "run-command/basic", ["terminal-and-shell"]),
        ("practises", "read-docker-version/basic", ["docker"]),
    ]
    assert "Only if Docker is installed" in next(
        op["action"] for key, op in ops.items() if key.endswith("//docker-version"))
    assert ("practises", "change-container/basic", ["docker-compose"]) in demands("restart-hung-app")
    assert ("practises", "compare-instances/basic", []) in demands("replace-postgresql")
    assert ("practises", "inspect-mount/basic", ["docker"]) in demands("compare-mount")
    assert ("practises", "map-write/basic", []) in demands("compare-mount")
    assert demands("rerun-after-switch") == [
        ("introduces", "query-pgadmin/basic", ["pgadmin"]),
        ("introduces", "compare-rows/basic", []),
    ]
    assert demands("adapt-lookup") == [("practises", "query-psql/intermediate", ["psql"])]
    assert demands("repeat-lookup") == [
        ("practises", "query-psql/basic", ["psql"]),
        ("practises", "compare-rows/intermediate", []),
    ]
    assert demands("compare-choices") == [("assesses", "compare-rows/basic", [])]
    assert claims("compare-choices")[0].kind == "tool-free"
    assert demands("connect-and-compare-checkout") == [
        ("practises", "connect-host/basic", ["ssh"]),
        ("practises", "identify-checkout/basic", []),
    ]
    assert demands("identify-host") == [("assesses", "identify-checkout/basic", [])]
    assert demands("redeploy-and-compare") == [("requires", "compare-release/basic", [])]
    assert demands("verify-route") == [("assesses", "verify-route/basic", [])]
    assert demands("match-event") == [("assesses", "correlate-response/basic", [])]
    for name in ("check-viewer-binding", "recheck-publication", "capture-switch", "save-choices",
                 "apply-mount-patch", "advance-checkout"):
        assert claims(name) == []
    assert demands("locate-handler") == [("requires", "find-handler/basic", [])]
    assert demands("shell-versus-host") == [("introduces", "interpret-run/basic", [])]


def test_migrated_operations_use_exact_levels():
    for plan in load_plans().values():
        for step in scheduled(plan) + plan.get("checks", []):
            for op in step["operations"]:
                assert "tools" not in op
                for field in ("requires", "introduces", "practises", "assesses"):
                    assert not any(ref.startswith(("CMP:", "IND@")) for ref in op.get(field, []))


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
