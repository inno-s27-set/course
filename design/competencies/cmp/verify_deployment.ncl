{
  id = "CMP:verify_deployment",
  key = "verify_deployment",
  title = "Verify a deployed revision",
  status = "proposed",
  expected_performance = "The student can decide whether a specified endpoint serves the reviewed and tested revision and whether the required behavior is visible there.",
  rationale = "A customer may still be using an older build after the reviewed change passes CI.",
  observable_evidence = [
    "Compare the reviewed revision with the CI run and the build identifier returned by the target service.",
    "Replay the required scenario at that endpoint and compare the result with the requirement.",
    m%"
      Report version identity and behavior separately.
      If the identifier is missing, leave identity unresolved.
    "%,
  ],
} | (import "../competency.ncl")
