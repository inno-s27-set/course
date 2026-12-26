{
  id = "CMP:evaluate_repairs",
  key = "evaluate_repairs",
  title = "Evaluate competing repairs",
  status = "current",
  expected_performance = "The student can compare supplied changes against mandatory requirements and explain tradeoffs using the priorities staff provide.",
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
  lab_practice = "Compare reset builds, including a pair where neither qualifies and a pair where both meet the requirements.",
  exam = {
    coverage = "Required",
    summary = "Verified repair and live predictions for both candidates",
    area = "Evaluation",
    individual_evidence = "Report how the candidates differ, test a plausible wrong repair against the preferred one and submit the selected change with before and after results for both cases.",
    minimum = m%"
      Justify and verify the applied repair.
      The pilot guarantees a qualifying patch, so it cannot test rejecting all repairs and may offer no tradeoff between acceptable ones.
    "%,
  },
  dependencies = "[Reproduction](reproduce_discrepancy.md) and [diagnosis](diagnose_discrepancy.md) when evaluating repairs for the fault under investigation.",
  permitted_support = "See the [shared conditions for independent work](../README.md#conditions-for-independent-work).",
  rationale = "A reviewer must be able to spot a change that passes existing tests while violating a requirement on an uncovered case.",
} | (import "../competency.ncl")
