{
  id = "CMP:evaluate_repairs",
  key = "evaluate_repairs",
  title = "Evaluate competing repairs",
  status = "current",
  expected_performance = "The student can compare supplied changes against mandatory requirements and explain tradeoffs using the priorities staff provide.",
  rationale = "A reviewer must be able to spot a change that passes existing tests while violating a requirement on an uncovered case.",
  observable_evidence = [
    "Predict how each patch will behave, including when several patches fix the reported example.",
    "Find a case that exposes a plausible mistake and test the competing patches separately from the same starting state.",
    m%"
      Justify each verdict against the mandatory criteria, even when a patch exactly reverses the fault.
      A reversal can qualify, but recognizing it gives no evidence that it meets the requirements.
      See the [worked comparison](../README.md#when-both-repairs-pass-the-example).
    "%,
    m%"
      Rule out each patch that violates a mandatory criterion.
      Reject all candidates if none qualifies.
      Identify any missing evidence that prevents a decision.
    "%,
    "Among acceptable patches, explain what the preferred change gains and gives up, such as faster responses at the cost of more memory.",
    "If selecting a patch, apply it and verify the original failure and the working comparison case.",
  ],
} | (import "../competency.ncl")
