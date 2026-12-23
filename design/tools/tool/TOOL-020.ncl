{
  key = "playwright",
  kind = "framework",
  status = "proposed",
  title = "Playwright",
  group = "candidate",
  order = 1,
  setup = m%"
    Staff supply a browser installation, an end-to-end test and a saved trace for a failing run.
  "%,
  example = m%"
    [OP-008 · Run a supplied test](../../operations/op/OP-008.md)

    Replay the changed-vote test. At the failed assertion, compare the API response with the displayed choice counts in the trace.
  "%,
}
