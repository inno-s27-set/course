{
  id = "RISK:marking_delay",
  key = "marking_delay",
  title = "Report marking misses the grade deadline",
  status = "open",
  iteration = "S27",
  owner = "SET course lead",
  likelihood = "medium",
  impact = "high",
  event = "If locating decisive observations takes longer than budgeted, graders may rush reviews or leave attempts unresolved at the cutoff.",
  likelihood_reason = m%"
    [PP:slow_marking](../../pain-points/pp/slow_marking.md) reports slow written marking but supplies no timings for this short report.
    [ASM:group_schedule](../../assumptions/asm/group_schedule.md) may concentrate multiple groups on one TA.
  "%,
  impact_reason = "Late judgments can prevent evaluation of [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md) and [TOS:supported_passes](../../threshold-of-success/tos/supported_passes.md) and delay official grades under [CON:official_gradebook](../../constraints/con/official_gradebook.md).",
  review_trigger = m%"
    Review after pilot marking and daily during grading.
    Flag projected remaining review time above available staff hours before submission.
  "%,
  prevention = "Use consistent report locations, citations and a marking rota that budgets moderation separately.",
  contingency = "Reassign pending scripts to calibrated staff and escalate a projected deadline miss without dropping minimums.",
  verification = "Time a full group of reports separately from defenses, include disagreements and rechecks and compare totals per TA with the timetable.",
  remaining_exposure = "Borderline cases may cluster unevenly between groups.",
  next_review = m%"
    Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
    See [review responsibilities](../README.md#s27-review) and TASK-98.
  "%,
} | (import "../risk.ncl")
