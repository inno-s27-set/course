---
key: ruff
kind: linter
status: proposed
---

# TOOL-018 · Ruff

<!-- Generated from TOOL-018.ncl by render_tool_records.py -->

## Lab setup

Staff supply project settings and a file with a known warning.

## Example

[OP-016 · Run a supplied static check](../../operations/op/OP-016.md)

Compare `uv run ruff format --check .` with `uv run ruff check .`. Identify which command reports an unused variable.
