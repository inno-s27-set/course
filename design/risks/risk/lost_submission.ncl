{
  id = "RISK:lost_submission",
  key = "lost_submission",
  title = "Staff cannot retrieve the submitted revision",
  status = "open",
  iteration = "S27",
  owner = "Exam coordinator",
  likelihood = "medium",
  impact = "high",
  event = "If the submission service records only a moving branch or loses a receipt, staff may grade a later push or be unable to establish what arrived on time.",
  likelihood_reason = m%"
    The [proposed repository procedure](../../assessment/exam.md#proposed-report-in-the-assigned-repository) still requires a retrieval test.
    No earlier incident is assumed.
  "%,
  impact_reason = "Loss of the report or applied repair can leave both [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md) and [TOS:supported_passes](../../threshold-of-success/tos/supported_passes.md) unverifiable even after a successful defense.",
  review_trigger = m%"
    Review at lab 10 receipt and before grading.
    Flag a missing timestamp, identity mismatch or retrieved content differing from the captured revision.
  "%,
  prevention = "Capture student, attempt, revision, report, repair and server receipt together and return a confirmation.",
  contingency = m%"
    Preserve conflicting records, recover the authorized snapshot or request an approved replacement.
    Keep the case unresolved meanwhile.
  "%,
  verification = m%"
    Push another revision, interrupt the service and retrieve the original contents and time from a separate staff session.
    Reconcile all receipts.
  "%,
  remaining_exposure = "A backup sharing the same failure mode can disappear with the original.",
  next_review = m%"
    Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
    See [review responsibilities](../README.md#s27-review) and TASK-96.
  "%,
} | (import "../risk.ncl")
