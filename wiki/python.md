<!--
This file is generated. Do not edit it directly.
Edit wiki/python.ncl or its imports instead.
Regenerate with build.py.
-->

# Python project tools

<a id="dictionary"></a>

## Python dictionary

A dictionary maps each key to one value.
Assigning to an existing key replaces its value while keeping the number of keys unchanged.

> **Example.**
> After `seats = {"Ana": 4}` and `seats["Ana"] = 7`, looking up `seats["Ana"]` gives `7` and `len(seats)` is still `1`.

## uv

uv is a Python package and project manager.
It resolves dependencies, creates virtual environments and runs commands in a project’s environment.

> **Example.**
> Run `uv --version` to check the version selected by your shell.

See also · [PATH](shell.md#path) · [Nix devShell](devshell.md#compare-command-lookup)

## Ruff

Ruff is a Python linter and formatter.
The linter flags potential problems in source code, and the formatter applies a consistent layout.

## Pyright

Pyright is a static type checker for Python.
It uses annotations and inferred types to detect incompatible uses of values without running the program.

## Python interpreter

A Python interpreter executes Python code from scripts, modules or an interactive prompt.
It resolves imports using the active Python environment.

<a id="poe"></a>

## Poe the Poet (poe)

Poe the Poet (`poe`) is a task runner for Python projects.
It maps task names to commands, Python functions or sequences of other tasks.

## ty

ty is a static type checker and language server for Python.
It reports type errors and provides editors with type information about the code.

[All concepts](README.md#concepts)
