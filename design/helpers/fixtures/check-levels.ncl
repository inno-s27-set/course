let r = import "../../registry.ncl" in
let c = import "../../contracts.ncl" in
{
  EX-01 = {
    scope = "LAB-07//EX-01",
    checks-order = ["baseline-check"],
    checks.baseline-check = {
      prompt = "How did you verify startup and match the request to the write?",
      kind = 'Demonstration,
      guidance = "unknown",
      operations-order = ["trace"],
      operations.trace.action = "Run the smoke test and follow the request ID.",
      operations.trace.result = "The request ID matches the write.",
      operations.trace.requires = {},
      operations.trace.assesses = { levels = [r.competencies.run-known-revision.indicators.start-and-check.levels.basic, r.competencies.trace-behavior.indicators.match-events.levels.basic] },
      expected = "Show the launch directory, reset, smoke test and output. Explain the test and match its vote request to the write by highlighted ID.",
      limitations = "Supply startup and reset instructions and highlight the identifiers.",
    },
  },
  EX-02 = {
    scope = "LAB-07//EX-02",
    checks-order = ["filter-demo"],
    checks.filter-demo = {
      prompt = "How did you identify the changed row and verify both choices?",
      kind = 'Demonstration,
      operations-order = ["trace"],
      operations.trace.action = "Compare the rows by key.",
      operations.trace.result = "The choice changed for the same key.",
      operations.trace.requires = {},
      operations.trace.assesses = { levels = [r.competencies.inspect-stored-state.indicators.compare-rows.levels.basic] },
      expected = "Run the lookup before and after the vote. Match the keys and explain both choices.",
      guidance = "guided",
      limitations = "Supply the query and filter.\nNo adaptation is required.",
    },
  },
} | { _ : c.checkpoint }
