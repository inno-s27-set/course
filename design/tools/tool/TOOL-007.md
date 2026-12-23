---
key: git
kind: VCS
status: proposed
---

# TOOL-007 · Git

<!-- Generated from TOOL-007.ncl by render_tool_records.py -->

## Lab setup

Staff supply a checkout, a patch and a base revision.

## Example

[OP-009 · Deploy a revision to staging](../../operations/op/OP-009.md) · [OP-010 · Apply a supplied patch](../../operations/op/OP-010.md) · [OP-013 · Review a proposed change](../../operations/op/OP-013.md)

Run `git apply --check fix.patch` before `git apply fix.patch`. Inspect `git diff` and separate the repair from any earlier edits.
