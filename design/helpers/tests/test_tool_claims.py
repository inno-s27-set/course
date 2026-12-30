"""Tool relationships follow the live catalogue and validated schedule."""
from plans import load_plans, operation_tools, scheduled, scheduled_checks, tool_claims

ACTIVATE = "LVL@CMP:run-known-revision//activate-shell/basic"


def test_same_interface_preserves_both_demands():
    higher = ACTIVATE.replace("/basic", "/intermediate")
    op = dict(requires=dict(levels=[ACTIVATE]), practises=dict(levels=[higher]))
    claims = list(tool_claims(op))
    assert operation_tools(op) == ["TOOL@TOPIC:shell//terminal-and-shell", "TOOL@TOPIC:devshell//nix"]
    assert claims == [
        (relationship, level, tool)
        for relationship, level in (("requires", ACTIVATE), ("practises", higher))
        for tool in ("TOOL@TOPIC:shell//terminal-and-shell", "TOOL@TOPIC:devshell//nix")
    ]


def test_live_procedures_and_partial_performances():
    ops = {op["id"]: op for plan in load_plans().values()
           for step in scheduled(plan) + scheduled_checks(plan) for op in step.get("operations", [])}

    def claims(name):
        op, = [op for key, op in ops.items() if key.endswith("//" + name)]
        return list(tool_claims(op))

    def demands(name):
        return [(c.relationship, c.level.split("//")[-1], [c.tool.split("//")[-1]] if c.tool else [])
                for c in claims(name)]

    assert claims("recover")[0].level == ACTIVATE
    assert claims("match-control-event")[0].tool.endswith("//openobserve")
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
    assert claims("compare-choices")[0].tool is None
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
        for step in scheduled(plan) + scheduled_checks(plan):
            for op in step["operations"]:
                assert "tools" not in op
                for field in ("requires", "introduces", "practises", "assesses"):
                    assert not any(ref.startswith(("CMP:", "IND@")) for ref in op.get(field, []))
