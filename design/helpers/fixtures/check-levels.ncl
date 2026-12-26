let r = import "../../registry.ncl" in
let c = import "../../contracts.ncl" in
let week = r.outcomes.plan-07 in
{
  EX-01 = {
    check-order = ["baseline-check"],
    check-by-id.baseline-check = {
      prompt = "How did you verify startup and match the request to the write?",
      kind = "Baseline demonstration",
      outcomes = [week.verify-baseline, week.trace-vote],
      assesses = [
        r.competencies.run-known-revision.indicators.start-and-check.levels.basic,
        r.competencies.trace-behavior.indicators.match-events.levels.basic,
      ],
      evidence = "Show the launch directory, reset, smoke test and output. Explain the test and match its vote request to the write by highlighted ID.",
      limit = "Supply startup and reset instructions and highlight the identifiers.",
    },
  },
  EX-02 = {
    check-order = ["filter-demo"],
    check-by-id.filter-demo = {
      prompt = "How did you identify the changed row and verify both choices?",
      kind = "Sampled demonstration",
      outcomes = [week.trace-vote],
      assesses = [r.competencies.inspect-stored-state.indicators.compare-rows.levels.basic],
      evidence = "Run the lookup before and after the vote. Match the keys and explain both choices.",
      guidance = "guided",
      limit = "Supply the query and filter.\nNo adaptation is required.",
    },
  },
} | { _ : c.checkpoint }
