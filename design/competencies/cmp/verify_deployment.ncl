{
  id = "CMP:verify_deployment",
  key = "verify_deployment",
  title = "Verify a deployed revision",
  status = "proposed",
  expected_performance = "The student can decide whether a specified endpoint serves the reviewed and tested revision and whether the required behavior is visible there.",
  observable_evidence = [
    "Compare the reviewed revision with the CI run and the build identifier returned by the target service.",
    "Replay the required scenario at that endpoint and compare the result with the requirement.",
    m%"
      Report version identity and behavior separately.
      If the identifier is missing, leave identity unresolved.
    "%,
  ],
  lab_practice = "Check the vote switch on staging after a guided deployment.",
  exam = {
    coverage = "Not required",
    summary = "Matching reviewed, tested and deployed revisions",
    individual_evidence = m%"
      Given a changed build, show all three identifiers and the observed counts.
      Explain how a stale build could still pass the scenario.
    "%,
    minimum = m%"
      None proposed for this target.
      The local repair exam supplies no staging or CI comparison.
    "%,
  },
  dependencies = "[Judging compliance](judge_compliance.md) supports the behavior verdict.",
  permitted_support = m%"
    The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
    Staff supply the review and CI records, staging URL, build lookup and guided deployment steps.
  "%,
  rationale = "A customer may still be using an older build after the reviewed change passes CI.",
} | (import "../competency.ncl")
