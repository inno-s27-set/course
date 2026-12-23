---
key: pytest
kind: framework
status: proposed
---

# TOOL-010 · pytest

<!-- Generated from TOOL-010.ncl by render_tool_records.py -->

## Lab setup

Staff include pytest in the project dependencies and supply a test identifier and fixture.

## Example

[OP-008 · Run a supplied test](../../operations/op/OP-008.md)

Run `uv run pytest <test-id>` with the supplied identifier. Check that the selected case changes a vote and asserts both choice counts.
