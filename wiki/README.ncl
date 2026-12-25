{
  title = "SET student reference",
  introduction = m%"
    Start here even if you cannot connect to your VM or run the lab yet.
    Use **Find** in your browser to look up an error.
    Open a link in a new tab to keep your place in the lab.
  "%,
  groups = { concept = "Concepts", principle = "Principles", tool = "Tools" },
  symptoms = "Symptoms",
  problems = [
    {
      label = "Both repairs pass",
      target = "examples/shipping_fee.md",
      detail = "on the reported inputs",
    },
    {
      label = "The second run succeeds",
      target = "examples/second_run.md",
      detail = "with the same command",
    },
    {
      label = "The displayed value is wrong",
      target = "examples/missing_minutes.md",
      detail = "despite a successful request",
    },
    {
      label = "Permission denied (publickey)",
      target = "ssh.md#permission-denied-publickey",
      detail = "when connecting to the VM",
    },
    {
      label = "uv: command not found",
      target = "devshell.md#missing-command",
      detail = "or `zsh: command not found: uv`",
    },
    {
      label = "The wrong version of uv runs",
      target = "devshell.md#different-versions",
      detail = "after entering the lab shell",
    },
  ],
  footer = "[Contributing and keeping links working](CONTRIBUTING.md)",
}
