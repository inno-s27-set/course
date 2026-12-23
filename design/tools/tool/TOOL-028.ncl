{
  key = "terminal_and_shell",
  kind = "shell",
  status = "proposed",
  title = "Terminal and shell",
  group = "environment",
  order = 1,
  setup = m%"
    Staff identify the supported shells and give commands for the laptop and staging VM separately.
  "%,
  example = m%"
    [OP-004 · Find a request in the logs](../../operations/op/OP-004.md) by matching the response request ID to the local server output.

    [OP-011 · Activate the project environment](../../operations/op/OP-011.md) · [OP-009 · Deploy a revision to staging](../../operations/op/OP-009.md)

    Run `hostname` and `pwd` before starting setup. Check which machine and checkout will receive the next command.
  "%,
}
