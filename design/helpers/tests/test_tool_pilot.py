"""Conservative derivation for the curriculum pilot."""
from plans import HELPERS, load_plans, load_registry
from tool_pilot import ACTIVATE, audit, derive, selection


def test_current_mapping_and_examples():
    cases = audit(load_plans(), load_registry(HELPERS.parent))
    assert cases["L1/shell-versus-host"]["trial"] == [
        {"relationship": "introduces", "level": ACTIVATE, "procedure_tool": "nix"}
    ]
    recover = cases["1.1/recover"]
    assert {row["tool"].split("//")[-1]: row["category"] for row in recover["report"]} == {
        "nix": "Practised", "docker": "Mentioned", "python-interpreter": "Mentioned",
        "terminal-and-shell": "Mentioned",
    }
    assert recover["scheduled"] == []
    assert recover["trial"] == [
        {"relationship": "practises", "level": ACTIVATE, "procedure_tool": "nix"}
    ]
    assert cases["4.1/connect-and-compare-checkout"]["trial"][0]["procedure_tool"] == "ssh"
    match = cases["4.2/match-control-event"]
    assert match["scheduled"][0]["example"] == "openobserve"
    assert match["trial"][0]["evidence"] == "supplied_or_saved"
    capture = cases["7.2/capture-switch"]
    assert capture["scheduled"] == []
    assert capture["trial"][0]["relationship"] == "requires"
    assert capture["trial"][0]["procedure_tool"] == "browser-devtools"
    assert cases["7.2/locate-handler"]["trial"] == []
    assert cases["7.2/save-choices"]["trial"] == []
    lookup = cases["7.2/adapt-lookup"]
    assert lookup["scheduled"][0]["example"] == "psql"
    assert lookup["trial"] == [{"relationship": "practises", "level": lookup["scheduled"][0]["level"],
                                "one_of": ("psql", "pgadmin")}]
    check = cases["C7.2/compare-choices"]
    assert check["report"][0]["category"] == "Individual practical"
    assert check["scheduled"][0]["evidence"] == "supplied_or_saved"
    assert check["trial"][0]["relationship"] == "assesses"
    assert check["trial"][0]["example"] == "psql"


def test_same_interface_preserves_both_demands():
    higher = ACTIVATE.replace("/basic", "/intermediate")
    operation = {"requires": [ACTIVATE], "practises": [higher]}
    assert derive(operation, {ACTIVATE: ("nix",), higher: ("nix",)}, {}) == [
        {"relationship": "requires", "level": ACTIVATE, "procedure_tool": "nix"},
        {"relationship": "practises", "level": higher, "procedure_tool": "nix"},
    ]


def test_inventory_completeness_is_separate_from_learning():
    assert selection({}, False) == "unknown"
    assert selection({"tools": {"supporting": []}}, True) == "unknown"
    assert selection({"tools": {"supporting": [], "targeted": []}}, True) == "empty"
    for tools in [{}, {"tools": {"supporting": ["docker"]}}, {"tools": {"targeted": ["nix"]}}]:
        assert derive(dict(tools, role="assume", requires=["CMP:run-known-revision"]),
                      {ACTIVATE: ("nix",)}, {}) == []
