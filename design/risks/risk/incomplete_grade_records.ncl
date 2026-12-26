{
  id = "RISK:incomplete_grade_records",
  key = "incomplete_grade_records",
  title = "Grade records cannot support either audit",
  status = "open",
  iteration = "S27",
  owner = "SET course lead",
  likelihood = "medium",
  impact = "high",
  event = "When enrollment, Moodle grades and exam attempts use different identifiers or cutoffs, staff may omit students or combine evidence from incompatible attempts.",
  likelihood_reason = "[CON:official_gradebook](../../constraints/con/official_gradebook.md) identifies the official gradebook, but the [export](../../assessment/assessment.md#moodle-grade-export) spans multiple records and has no demonstrated end-to-end reconciliation.",
  impact_reason = m%"
    A wrong denominator can reverse [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md).
    One confirmed unsupported pass defeats [TOS:supported_passes](../../threshold-of-success/tos/supported_passes.md), while a missing file alone leaves uncertainty.
  "%,
  review_trigger = m%"
    Review before adopting the goals, at export and at the grade deadline.
    Flag unmatched IDs, duplicate attempts, unresolved grades or missing judgments.
  "%,
  prevention = "Date roster and withdrawal snapshots, link each pass to its supporting attempt and preserve authorized replacements separately.",
  contingency = m%"
    Reconcile against originals, isolate unresolved cases and apply the [evidence bounds](../../threshold-of-success/README.md#evaluating-s27).
    Report confirmed exceptions separately from unknowns.
  "%,
  verification = m%"
    Use synthetic late entrants, withdrawals, absences, interruptions and repeats.
    After service shutdown, reconstruct both verdicts at the grade deadline.
    Count only the first valid completed regular sitting or authorized replacement for cohort attainment.
    Audit every official pass by the cutoff, including approved repeats and retained judgments.
  "%,
  remaining_exposure = "Correct matching cannot recover evidence that was never collected.",
  next_review = m%"
    Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
    See [review responsibilities](../README.md#s27-review) and TASK-99.
  "%,
} | (import "../risk.ncl")
