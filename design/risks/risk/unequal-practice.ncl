{
  id = "RISK:unequal-practice",
  key = "unequal-practice",
  title = "Unequal practice goes unnoticed",
  status = "open",
  iteration = "S27",
  owner = "Lab instructor",
  likelihood = "medium",
  impact = "high",
  event = "When one partner or a helper chooses the evidence, an individual may receive participation credit without practising the decision.",
  likelihood-reason = m%"
    [PP:unequal-participation](../../pain-points/pp/unequal-participation.md) reports approval-only participation.
    Individual forks reduce shared work but cannot rule out help under [ASM:undisclosed-help](../../assumptions/asm/undisclosed-help.md).
  "%,
  impact-reason = m%"
    Missed practice threatens [TOS:cohort-attainment](../../threshold-of-success/tos/cohort-attainment.md).
    Treating guided participation as proof of independence could undermine [TOS:supported-passes](../../threshold-of-success/tos/supported-passes.md) and [CON:individual-authorship](../../constraints/con/individual-authorship.md).
  "%,
  review-trigger = m%"
    Review during labs 2–9.
    Check visit notes for missed students or inability to explain a change without the partner.
  "%,
  prevention = "Schedule individual visits, distinguish help from independent choices and keep formative completion separate from exam judgments.",
  contingency = m%"
    Offer a make-up for a missed visit.
    After a [guided demonstration](../../assessment/assessment.md#spot-check-roster), keep the check complete and offer a fresh prompt for practice.
  "%,
  verification = "Reconcile due and completed visits per student and check that a guided record alone never satisfies an exam minimum.",
  remaining-exposure = "A short visit samples only one choice and cannot establish authorship of all work.",
  next-review = m%"
    Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
    See [review responsibilities](../README.md#s27-review) and TASK-25 for scheduling, TASK-93 for observed visits and TASK-98 for grading.
  "%,
} | (import "../risk.ncl")
