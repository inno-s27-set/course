{
  key = "ruff",
  kind = "linter",
  status = "proposed",
  title = "Ruff",
  group = "candidate",
  order = 2,
  setup = "Staff supply project settings and a file with a known warning.",
  example = m%"
    [OP-016 · Run a supplied static check](../../operations/op/OP-016.md)

    Compare `uv run ruff format --check .` with `uv run ruff check .`. Identify which command reports an unused variable.
  "%,
}
