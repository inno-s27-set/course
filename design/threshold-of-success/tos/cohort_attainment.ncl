{
  id = "TOS:cohort_attainment",
  key = "cohort_attainment",
  title = "Students independently investigate and verify a repair",
  status = "proposed",
  iteration = "S27",
  reviewer = "SET course lead",
  failure = m%"
    Too many students still need someone else to choose the evidence or tell them whether a repair works.
  "%,
  success = m%"
    Students can explain an incident in a familiar system, justify a repair and defend their reasoning when the evidence changes.
    They may already know the fault and inspect [all patches](../../course-decisions/cdr/release_changes_together.md) throughout.
  "%,
  goal = m%"
    By the deadline for submitting regular S27 course grades, at least 85% of the cohort must demonstrate all three [exam minimums](../../assessment/grading.md#proposed-minimums) individually.
  "%,
  rationale = m%"
    Even if every pass is justified, a course that prepares only a small subset leaves [Software Project teams](../../curriculum/swp-evidence.md) dependent on specialists for routine investigation.
    [PP:debugging_information](../../pain-points/pp/debugging_information.md) and [PP:system_understanding](../../pain-points/pp/system_understanding.md) describe difficulties finding evidence and understanding the system.

    Keep the earlier 85% ambition provisionally as a limit on how many students SET can leave unprepared.
    At the planned size of 250 this requires 213 demonstrations and leaves at most 37 students short.
    An 80% floor would allow two whole groups of 25 to fall short.
    The [eight practice labs](../../curriculum/weeks.md#timing-assumptions), familiar system and supplied repairs make rehearsal possible.
    The earlier reports give no attainment baseline.
    Check the proposed tolerance with SWP instructors and trial the complete sequence with first-year students before adoption.
  "%,
  evidence_collection = m%"
    The examining TA records three separate judgments for the same student and incident.

    1. **Investigation** in [PLAN-10](../../plans/plan/PLAN-10/README.md).
       Reproduce the failure and working comparison, predict how two causes differ, match observations across a boundary and explain both outcomes ([CMP:reproduce_discrepancy](../../competencies/cmp/reproduce_discrepancy.md), [CMP:trace_behavior](../../competencies/cmp/trace_behavior.md), [CMP:diagnose_discrepancy](../../competencies/cmp/diagnose_discrepancy.md)).
    2. **Evaluation** in the frozen submission.
       Distinguish repairs from the same baseline, judge each required criterion, expose a missed violation with an adapted check and verify the applied repair on both cases ([CMP:evaluate_repairs](../../competencies/cmp/evaluate_repairs.md), [CMP:judge_compliance](../../competencies/cmp/judge_compliance.md), [CMP:evaluate_check](../../competencies/cmp/evaluate_check.md)).
    3. **Independence** in [PLAN-11](../../plans/plan/PLAN-11/README.md) or an equivalent early defense.
       Reproduce decisive evidence, predict both repairs on a changed case before running anything, choose and interpret a check and explain what the next results would mean.

    Allow [course references and conventional tools](../../delivery/independent-work.md#references-tools-and-human-help), without AI or peer help.
    Give the investigative goal without naming a tool.
    Accept any method that distinguishes the predictions.
    Record the prompt, reasoning, observation and help under the [live marking guide](../../assessment/grading.md#mark-the-live-defense).
    A neutral reminder is allowed.
    A supplied evidence source leaves independent selection undemonstrated unless the student makes a fresh choice.
  "%,
  evaluation = m%"
    The course lead reconciles the official S27 enrollment list with formal withdrawals effective by the cutoff.
    Include late entrants and everyone still enrolled, even if absent.
    Report withdrawals separately.
    Count each student once in the denominator and once in the numerator only if all three judgments are demonstrated.

    Use the TA's cited report, captured repair and defense notes from the regular sitting.
    Include an authorized replacement for an interrupted or excused sitting completed by the cutoff.
    Use the first valid completed sitting, with no mixing of attempts.
    Report subsequent retakes separately.
    A recorded unmet minimum or confirmed absence without an outstanding excuse contributes zero.
    An unresolved interruption, pending excused sitting or lost evidence that could change the result is unknown.
    Apply the [evidence bounds](../README.md#evaluating-s27) and retain the dated counts, exclusions and limitations.
  "%,
} | (import "../tos.ncl")
