{
  id = "CMP:evaluate_check",
  key = "evaluate_check",
  title = "Judge whether a check can detect a violation",
  status = "proposed",
  expected_performance = "Given a requirement and a passing check, the student can show which violations the check would catch and which could escape.",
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
  lab_practice = "Find a wrong distribution with the correct total and strengthen the assertion.",
  exam = {
    coverage = "Required",
    summary = "Missed violation and adapted check on both outcomes",
    area = "Evaluation",
    individual_evidence = m%"
      Show why the supplied check passes a violation.
      Report runs of the adapted check on the wrong and compliant results and name a remaining gap.
    "%,
    minimum = m%"
      Demonstrate that the revision catches the missed violation while accepting the compliant result.
      One successful adaptation gives limited evidence about other kinds of gaps.
    "%,
  },
  dependencies = m%"
    [Judging compliance](judge_compliance.md) supplies the expected behavior for the comparison.
    A hypothetical wrong result is enough to expose a gap without diagnosing a fault in the application.
  "%,
  permitted_support = m%"
    The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
    Staff supply runnable examples, sample outputs and editing instructions.
    The student independently chooses the counterexample and the revision, then explains the before and after results.
  "%,
  rationale = "A team relying on a passing suite needs to know which regressions could still reach users.",
} | (import "../competency.ncl")
