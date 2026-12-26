{
  id = "CMP:interpret_ci_run",
  key = "interpret_ci_run",
  title = "Interpret a CI run",
  status = "proposed",
  expected_performance = "The student can determine which checks ran for a change, where execution stopped and which results remain unavailable.",
  observable_evidence = [
    "Match the run to the revision and triggering event.",
    "Follow job dependencies to the failed step and cite its diagnostic.",
    "Distinguish failed, passed and skipped checks and choose the next action supported by the log.",
  ],
  lab_practice = "Read a build failure that prevents the vote-counting tests from starting.",
  exam = {
    coverage = "Not required",
    summary = "Distinguishing failed and skipped checks",
    individual_evidence = m%"
      Inspect a run where unit tests passed but API setup failed.
      Show which assertion results are missing and what to inspect before rerunning.
    "%,
    minimum = m%"
      None proposed for this target.
      Students can verify a candidate locally without reading a workflow.
    "%,
  },
  dependencies = "Use the revision identified when [running a known revision](run_known_revision.md).",
  permitted_support = m%"
    The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
    Staff supply a workflow diagram, revision and two short run logs.
  "%,
  rationale = m%"
    A release reviewer can match the right revision to staging yet mistake a missing API result for a failing assertion.
    See the [integration example](../../plans/integration.md#proposed-practice-and-checks).
  "%,
} | (import "../competency.ncl")
