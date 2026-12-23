---
key: direnv
kind: CLI
status: proposed
---

# TOOL-022 · direnv

<!-- Generated from TOOL-022.ncl by render_tool_records.py -->

## Lab setup

Staff supply installation instructions, a hook for each supported shell and a reviewed `.envrc` that activates the Nix environment.

## Example

[OP-011 · Activate the project environment](../../operations/op/OP-011.md)

1. Install direnv and enable the hook in the shell startup file.
2. Open a fresh terminal, enter the checkout and read `.envrc` and the scripts it loads.
3. Run `direnv allow` only after checking that you trust them.
4. Verify `command -v uv` and `uv --version` after leaving and re-entering the directory.
5. Review changes before allowing them again.
