{
  key = "lab_script",
  kind = "script",
  status = "proposed",
  title = "Course script (./lab)",
  group = "supplied",
  order = 2,
  setup = m%"
    Staff ship the proposed [deployment script](../../topics/integration.md) in the lab repository and document its checks.
  "%,
  example = m%"
    [OP-009 · Deploy a revision to staging](../../operations/op/OP-009.md)

    On the staging VM, run `./lab deploy` in the verified checkout. Compare the reported revision with the merged commit and check the URL from the laptop.
  "%,
}
