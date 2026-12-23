{
  key = "python_interpreter",
  kind = "interpreter",
  status = "proposed",
  title = "Python interpreter",
  group = "lab",
  order = 5,
  setup = m%"
    Staff specify the Python version and provide a script in the project environment.
  "%,
  example = m%"
    [OP-002 · Run a Python program](../../operations/op/OP-002.md)

    Run `uv run python --version` and then `uv run python count_votes.py`. Here uv selects the environment and the Python interpreter executes the file.
  "%,
}
