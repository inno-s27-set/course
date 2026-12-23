{
  key = "pytest",
  kind = "framework",
  status = "proposed",
  title = "pytest",
  group = "lab",
  order = 6,
  setup = m%"
    Staff include pytest in the project dependencies and supply a test identifier and fixture.
  "%,
  example = m%"
    [OP-008 · Run a supplied test](../../operations/op/OP-008.md)

    Run `uv run pytest <test-id>` with the supplied identifier. Check that the selected case changes a vote and asserts both choice counts.
  "%,
}
