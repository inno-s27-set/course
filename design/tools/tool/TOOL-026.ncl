{
  key = "poe",
  kind = "task_runner",
  status = "proposed",
  title = "Poe the Poet (poe)",
  group = "supplied",
  order = 1,
  setup = m%"
    If the lab uses Poe, staff include `poethepoet` in the project’s Python development dependencies and supply the task names.
  "%,
  example = m%"
    [OP-011 · Activate the project environment](../../operations/op/OP-011.md) · [OP-008 · Run a supplied test](../../operations/op/OP-008.md)

    Install it with the other dependencies using the lab’s uv sync command. For a supplied task named `test`, run `uv run poe test` and identify the result. Students need no practice writing or configuring Poe tasks.
  "%,
}
