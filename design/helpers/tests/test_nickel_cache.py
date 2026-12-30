"""Compare warm Nickel exports with direct evaluation after source changes."""
import json
import os
from unittest.mock import patch

import pytest

import plans


def fresh_export(path, contract=None):
    with patch.object(plans, "source_fingerprint", return_value=None):
        return plans.export_nickel(path, contract)


def test_swapped_import_targets(tmp_path):
    main = tmp_path / "main.ncl"
    main.write_text('[import "left.ncl", import "right.ncl"]')
    left, right = tmp_path / "left.ncl", tmp_path / "right.ncl"
    for value in ("8", "9"):
        (tmp_path / value).write_text(value)
    left.symlink_to("8")
    right.symlink_to("9")
    assert plans.export_nickel(main) == [8, 9]

    left.unlink()
    right.unlink()
    left.symlink_to("9")
    right.symlink_to("8")
    assert plans.export_nickel(main) == fresh_export(main) == [9, 8]


def test_transitive_edit_with_restored_mtime(tmp_path):
    main = tmp_path / "main.ncl"
    main.write_text('import "mid.ncl"')
    (tmp_path / "mid.ncl").write_text('import "leaf.ncl"')
    leaf = tmp_path / "leaf.ncl"
    leaf.write_text("1")
    assert plans.export_nickel(main) == 1

    before = leaf.stat()
    leaf.write_text("7")
    os.utime(leaf, ns=(before.st_atime_ns, before.st_mtime_ns))
    assert plans.export_nickel(main) == fresh_export(main) == 7


def test_checkout_isolation_and_contract_identity(tmp_path):
    target = tmp_path / "type.ncl"
    target.write_text("Number")
    contract = tmp_path / "contract.ncl"
    contract.symlink_to(target)
    with patch.object(plans, "nickel_run", wraps=plans.nickel_run) as run:
        for name in ("first", "second"):
            main = tmp_path / name / "main.ncl"
            main.parent.mkdir()
            main.write_text("1")
            assert plans.export_nickel(main, contract) == 1
            assert plans.export_nickel(main, contract) == 1
            assert f'import {json.dumps(str(contract))}' in run.call_args.args[0]
        assert run.call_count == 2

    target.write_text("String")
    with pytest.raises(ValueError) as fresh:
        fresh_export(main, contract)
    with pytest.raises(ValueError) as cached:
        plans.export_nickel(main, contract)
    assert str(cached.value) == str(fresh.value)
