{
  key = "live-defense",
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
        The [written report and repair](submit-exam-report.md) show the result a student submitted.
        Even [supervised work](supervised-investigation.md) leaves uncertainty about outside help.
        We need evidence of [individual reasoning](../../constraints/con/individual-authorship.md) even if a student has seen a complete solution.
      "%,
    },
    {
      heading = "Decision and consequences",
      text = m%"
        Replaying the submitted solution lets a student demonstrate a familiar sequence, but a rehearsed explanation can survive an exact replay.
        In the [individual defense](../../assessment/exam.md#individual-defense), have the TA change an input or observation.
        Ask the student to predict how two repairs behave, justify both predictions, then choose, run and interpret a check.
        This gives the TA direct evidence of how the student adapts an explanation.
        It cannot establish who produced every part of the original submission.

        Reserve lab 11 for defenses, subject to [timetable confirmation](../../constraints/con/exam-timetable.md).
        With [one TA for 25 students](../../constraints/con/group-staffing.md), even a ten-minute slot exceeds the [available defense time](../../constraints/con/defense-capacity.md) if nobody volunteers early.
      "%,
    },
    {
      heading = "S27 review",
      text = m%"
        The changed case tests the independent choice required by [TOS:cohort-attainment](../../threshold-of-success/tos/cohort-attainment.md) and [TOS:supported-passes](../../threshold-of-success/tos/supported-passes.md) even after guided practice ([RISK:unequal-practice](../../risks/risk/unequal-practice.md)) or a revealing patch ([RISK:revealing-repairs](../../risks/risk/revealing-repairs.md)).
        The defense also creates a [capacity risk](../../risks/risk/defense-capacity.md) and can introduce [unequal prompting](../../risks/risk/inconsistent-prompting.md).
      "%,
    },
    {
      heading = "Revisit when",
      text = m%"
        Confirm the [group assignments](../../assumptions/asm/group-schedule.md) and rehearse with no early volunteers.
        [Time the full slot](../../assessment/exam.md#defense-capacity), including scoring and transitions, and allow for [outstanding checkpoint defenses](../../assessment/assessment.md#missed-checkpoint-defenses).
        If the group cannot fit in lab 11 without cutting the prediction, explanation or check, arrange extra assessment time before publishing the schedule.
        Reconsider the format if staff cannot give every student that opportunity.
        If independent reviewers disagree about whether a hint supplied the answer, revise the prompt and repeat calibration before grading.
      "%,
    },
  ],
} | (import "../decision.ncl")
