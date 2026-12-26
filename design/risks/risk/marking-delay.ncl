{
  id = "RISK:marking-delay",
  key = "marking-delay",
  title = "Report marking misses the grade deadline",
  status = "open",
  iteration = "S27",
  owner = "SET course lead",
  likelihood = "medium",
  impact = "high",
  event = "If locating decisive observations takes longer than budgeted, graders may rush reviews or leave attempts unresolved at the cutoff.",
  likelihood-reason = m%"
    [PP:slow-marking](../../pain-points/pp/slow-marking.md) reports slow written marking but supplies no timings for this short report.
    [ASM:group-schedule](../../assumptions/asm/group-schedule.md) may concentrate multiple groups on one TA.
  "%,
  impact-reason = "Late judgments can prevent evaluation of [TOS:cohort-attainment](../../threshold-of-success/tos/cohort-attainment.md) and [TOS:supported-passes](../../threshold-of-success/tos/supported-passes.md) and delay official grades under [CON:official-gradebook](../../constraints/con/official-gradebook.md).",
  review-trigger = m%"
    Review after pilot marking and daily during grading.
    Flag projected remaining review time above available staff hours before submission.
  "%,
  prevention = "Use consistent report locations, citations and a marking rota that budgets moderation separately.",
  contingency = "Reassign pending scripts to calibrated staff and escalate a projected deadline miss without dropping minimums.",
  verification = "Time a full group of reports separately from defenses, include disagreements and rechecks and compare totals per TA with the timetable.",
  remaining-exposure = "Borderline cases may cluster unevenly between groups.",
  next-review = m%"
    Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
    See [review responsibilities](../README.md#s27-review) and TASK-98.
  "%,
} | (import "../risk.ncl")
