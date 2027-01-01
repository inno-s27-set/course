{
  key = "allocate-lab-time",
  title = "Reserve setup time and keep the lab 10 quiz",
  status = "Provisional schedule",
  introduction = m%"
    Plan the [scheduled hours](../../constraints/con/course-workload.md) within the [group staffing limit](../../constraints/con/group-staffing.md).
    The [distribution of groups across time slots](../../assumptions/asm/group-schedule.md) remains unverified.
    The [individual exam](../../assessment/exam.md) replaces the recorded project in planning.
    Its logistics and rubric remain open.
  "%,
  sections = [
    {
      heading = "Lab time",
      text = m%"
        Within the [course budget](../../constraints/con/course-workload.md), reserve most of lab 1 for setup and recovery.
        This leaves [800 minutes of investigation](../../constraints/con/investigation-time.md) across labs 2–9.
        Revisit the allocation if setup on student machines takes longer.
        The [earlier setup report](../../pain-points/pp/setup-delays.md) gives a reason to test this allowance, but supplies no duration for sizing it.

        Keep nine graded labs and start labs 2–10 with a 15-minute paper quiz.
        Keeping the last quiz leaves [165 minutes](../../constraints/con/exam-timetable.md) for the supervised exam.
        Reserve lab 11 for defenses, subject to timetable confirmation.
        Check [defense capacity](../../assessment/exam.md#defense-capacity) with no early volunteers and account for outstanding [practical checks](../../assessment/assessment.md#missed-practical-checks).

        The in-class exam frees the five independent hours previously [budgeted for a recording](../../curriculum/overview.md#delivery-constraints).
        It places the whole investigation and submission inside lab 10, so time both together before committing to the schedule.
      "%,
    },
    {
      heading = "Opening quizzes",
      text = m%"
        Use [closed-book conceptual questions](../../assessment/assessment.md#quiz-weights) at the start of the lab.
        Supply the commands and observations so a prepared student can reason about a changed case within the allotted time.
        Check completion times with a practice paper before fixing the amount of reading.

        The [handoff](https://github.com/inno-s27-set/course/blob/41a55d0001a4e49c21830c2183d8ea3127700e36/design/handoff.md#quiz-format-and-timing) also calls for a Python placement quiz at the start of lab 1.
        The [current schedule](../../views/workload.md#student-minutes-by-week) allocates all 180 minutes to exercises and the [quiz sequence](../../../students/quizzes.md#what-to-revise) starts in lab 2.
        A diagnostic could reveal [prior experience](../../assumptions/asm/prior-tool-experience.md) but would take time from setup.
        Its duration and grading status are unresolved.
        The current [best-eight calculation](../../assessment/assessment.md#quiz-weights) includes only the nine quizzes in labs 2–10.
      "%,
    },
    {
      heading = "S27 review",
      text = m%"
        Reserving setup time addresses [RISK:concurrent-downloads](../../risks/risk/concurrent-downloads.md) and [RISK:laptop-differences](../../risks/risk/laptop-differences.md) to protect practice for [TOS:cohort-attainment](../../threshold-of-success/tos/cohort-attainment.md).
        It leaves repeat starts untested.
        [Keeping the quiz reduces recovery time in lab 10](../../risks/risk/investigation-timeout.md).
      "%,
    },
    {
      heading = "Revisit when",
      text = m%"
        Compare keeping the ninth quiz with using all 180 minutes for the exam.
        Keeping it preserves the [planned quiz sequence](../../assessment/assessment.md) but leaves less time to recover from startup or submission failures.
        If the [exam pilot](../../assessment/exam.md#lab-10) fits only without the quiz, reconsider its placement.
        If the defense schedule exceeds lab 11 capacity, arrange additional assessment time before publishing the schedule.
      "%,
    },
  ],
} | (import "../decision.ncl")
