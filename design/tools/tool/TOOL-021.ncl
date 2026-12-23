{
  key = "ripgrep",
  kind = "CLI",
  status = "proposed",
  title = "ripgrep",
  group = "candidate",
  order = 5,
  setup = m%"
    Staff include `rg` in the shell and supply a log message from the running revision.
  "%,
  example = m%"
    [OP-007 · Find a call in source code](../../operations/op/OP-007.md)

    Run `rg -F 'vote recorded'` for that example message. Follow the matching line back to the call that supplied the vote.
  "%,
}
