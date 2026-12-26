{
  id = "CMP:evaluate_check",
  key = "evaluate_check",
  title = "Judge whether a check can detect a violation",
  status = "proposed",
  expected_performance = "Given a requirement and a passing check, the student can show which violations the check would catch and which could escape.",
  rationale = "A team relying on a passing suite needs to know which regressions could still reach users.",
  observable_evidence = [
    "Identify the inputs exercised and the values the check actually compares.",
    m%"
      Predict a wrong result that would still pass.
      Show why the check accepts it and which requirement it violates.
    "%,
    m%"
      Adapt the input or assertion and demonstrate that the revised check rejects the wrong result and accepts a compliant one.
      When [both repairs pass a known example](../README.md#when-both-repairs-pass-the-example), explain which changed input and expected values distinguish them and run the revised check on each.
      Name a case still untested.
    "%,
  ],
} | (import "../competency.ncl")
