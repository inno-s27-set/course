{
  id = "CDR:live_defense",
  key = "live_defense",
  title = "Check individual reasoning in a live defense",
  status = "Current exam direction, capacity unverified",
  introduction = m%"
    Current exam direction, 20 December 2026.
    Capacity remains unverified.
  "%,
  sections = [
    {
      heading = "What can the submission establish?",
      text = m%"
        A report and passing checks show the result a student submitted.
        Even under supervision, [personal laptops](../../constraints/con/supervision_limits.md) leave uncertainty about outside help.
        We need evidence of [individual reasoning](../../constraints/con/individual_authorship.md) even if a student has seen a complete solution.
      "%,
    },
    {
      heading = "Decision and consequences",
      text = m%"
        Replaying the submitted solution lets a student demonstrate a familiar sequence, but a rehearsed explanation can survive an exact replay.
        In the [individual defense](../../assessment/exam.md#individual-defense), have the TA change an input or observation.
        Ask the student to predict how two repairs behave, justify the prediction and demonstrate a check.
        This gives the TA direct evidence of how the student adapts an explanation.
        It cannot establish who produced every part of the original submission.

        Each student needs time with a TA under comparable conditions.
        With [one TA for 25 students](../../constraints/con/group_staffing.md), even a ten-minute slot exceeds the [available defense time](../../constraints/con/defense_capacity.md) if nobody volunteers early.
      "%,
    },
    {
      heading = "S27 review",
      text = m%"
        The changed case tests the independent choice required by [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md) and [TOS:supported_passes](../../threshold-of-success/tos/supported_passes.md) even after guided practice ([RISK:unequal_practice](../../risks/risk/unequal_practice.md)) or a revealing patch ([RISK:revealing_repairs](../../risks/risk/revealing_repairs.md)).
        The defense also creates a [capacity risk](../../risks/risk/defense_capacity.md) and can introduce [unequal prompting](../../risks/risk/inconsistent_prompting.md).
      "%,
    },
    {
      heading = "Revisit when",
      text = m%"
        [Time the full slot](../../assessment/exam.md#defense-capacity), including scoring and transitions.
        If shortening it removes the opportunity to explain and check a prediction, seek extra capacity.
        Reconsider the format if staff cannot give every student that opportunity.
        If independent reviewers disagree about whether a hint supplied the answer, revise the prompt and repeat calibration before grading.
      "%,
    },
  ],
} | (import "../decision.ncl")
