{
  id = "CMP:interpret_ci_run",
  key = "interpret_ci_run",
  title = "Interpret a CI run",
  status = "proposed",
  expected_performance = "The student can determine which checks ran for a change, where execution stopped and which results remain unavailable.",
  rationale = m%"
    A release reviewer can match the right revision to staging yet mistake a missing API result for a failing assertion.
    See the [integration example](../../plans/integration.md#proposed-practice-and-checks).
  "%,
  observable_evidence = [
    "Match the run to the revision and triggering event.",
    "Follow job dependencies to the failed step and cite its diagnostic.",
    "Distinguish failed, passed and skipped checks and choose the next action supported by the log.",
  ],
} | (import "../competency.ncl")
