{
  key = "uv",
  kind = "CLI",
  status = "proposed",
  title = "uv",
  group = "environment",
  order = 4,
  setup = "Staff supply a project with uv available and identify its Python entry point.",
  example = m%"
    [OP-002 · Run a Python program](../../operations/op/OP-002.md)

    For a lab script named `count_votes.py`, run `uv run python count_votes.py` from the project directory.
    A successful exit alone cannot tell you which checkout you ran.

    [OP-011 · Activate the project environment](../../operations/op/OP-011.md)

    Run the supplied `uv sync` command in the project directory and check that the required development dependencies are available.
  "%,
}
