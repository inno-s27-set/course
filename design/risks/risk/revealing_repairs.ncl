{
  id = "RISK:revealing_repairs",
  key = "revealing_repairs",
  title = "Repair candidates give away the diagnosis",
  status = "open",
  iteration = "S27",
  owner = "Exam coordinator",
  likelihood = "medium",
  impact = "high",
  event = "A student may earn credit by reciting a rehearsed diagnosis or reversing the known fault without testing alternatives or explaining a changed case.",
  likelihood_reason = m%"
    The [initial repository](../../assessment/exam.md#lab-10) contains the solution candidates.
    No shortcut trial has established whether the rubric catches this.
  "%,
  impact_reason = "An apparent demonstration could inflate [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md) and leave an unsupported pass under [TOS:supported_passes](../../threshold-of-success/tos/supported_passes.md).",
  review_trigger = m%"
    Review before each incident release.
    Flag any minimum awarded for replay alone or a choice supplied by a hint.
  "%,
  prevention = m%"
    Keep the working source and all diffs available.
    Require competing predictions from the symptom, matched observations, a working comparison and a possible falsifier.
    Change one condition live and observe the student justify both repair predictions before execution, then choose and interpret a check.
  "%,
  contingency = m%"
    Identify the unsupported judgment.
    Revise the prompt or scoring example and repeat calibration with the same access to patches.
  "%,
  verification = m%"
    Use the [exam pilot checks](../../checks.md#exam-pilot-and-grading) for the supervised investigation (TASK-95) and marking calibration (TASK-98).
    Have two TAs independently score the [memorized and justified reversals](../../assessment/grading.md#worked-example--reversing-the-fault) and compare which choices they credited.
  "%,
  remaining_exposure = "Even sound justification cannot prove unaided discovery of the original fault.",
  next_review = m%"
    Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
    See [review responsibilities](../README.md#s27-review) and the [exam pilot](../../checks.md#exam-pilot-and-grading).
  "%,
} | (import "../risk.ncl")
