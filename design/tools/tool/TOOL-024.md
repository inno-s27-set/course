---
key: python_interpreter
kind: interpreter
status: proposed
---

# TOOL-024 · Python interpreter

<!-- Generated from TOOL-024.ncl by render_tool_records.py -->

## Lab setup

Staff specify the Python version and provide a script in the project environment.

## Example

[OP-002 · Run a Python program](../../operations/op/OP-002.md)

Run `uv run python --version` and then `uv run python count_votes.py`. Here uv selects the environment and the Python interpreter executes the file.
