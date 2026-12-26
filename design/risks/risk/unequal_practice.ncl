{
  id = "RISK:unequal_practice",
  key = "unequal_practice",
  title = "Unequal practice goes unnoticed",
  status = "open",
  iteration = "S27",
  owner = "Lab instructor",
  likelihood = "medium",
  impact = "high",
  event = "When one partner or a helper chooses the evidence, an individual may receive participation credit without practising the decision.",
  likelihood_reason = m%"
    [PP:unequal_participation](../../pain-points/pp/unequal_participation.md) reports approval-only participation.
    Individual forks reduce shared work but cannot rule out help under [ASM:undisclosed_help](../../assumptions/asm/undisclosed_help.md).
  "%,
  impact_reason = m%"
    Missed practice threatens [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md).
    Treating guided participation as proof of independence could undermine [TOS:supported_passes](../../threshold-of-success/tos/supported_passes.md) and [CON:individual_authorship](../../constraints/con/individual_authorship.md).
  "%,
  review_trigger = m%"
    Review during labs 2–9.
    Check visit notes for missed students or inability to explain a change without the partner.
  "%,
  prevention = "Schedule individual visits, distinguish help from independent choices and keep formative completion separate from exam judgments.",
  contingency = m%"
    Offer a make-up for a missed visit.
    After a [guided demonstration](../../assessment/assessment.md#spot-check-roster), keep the check complete and offer a fresh prompt for practice.
  "%,
  verification = "Reconcile due and completed visits per student and check that a guided record alone never satisfies an exam minimum.",
  remaining_exposure = "A short visit samples only one choice and cannot establish authorship of all work.",
  next_review = m%"
    Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
    See [review responsibilities](../README.md#s27-review) and TASK-25 for scheduling, TASK-93 for observed visits and TASK-98 for grading.
  "%,
} | (import "../risk.ncl")
