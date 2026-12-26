{
  id = "CDR:allocate_lab_time",
  key = "allocate_lab_time",
  title = "Reserve setup time and keep the lab 10 quiz",
  status = "Provisional schedule",
  introduction = m%"
    Working allocations from the [earlier course plan](../../handoff.md).
    The [individual exam](../../assessment/exam.md) replaces the recorded project in planning.
    Its logistics and rubric remain open.
  "%,
  sections = [
    {
      heading = "Lab time",
      text = m%"
        Within the [course budget](../../constraints/con/course_workload.md), have lab 0 share the week 1 setup allowance and reserve most of lab 1 for setup and recovery.
        This leaves [800 minutes of investigation](../../constraints/con/investigation_time.md) across labs 2–9.
        Revisit the allocation if setup on student machines takes longer.
        The [earlier setup report](../../pain-points/pp/setup_delays.md) gives a reason to test this allowance, but supplies no duration for sizing it.

        Keep nine graded labs and start labs 2–10 with a 15-minute paper quiz.
        Keeping the last quiz leaves [165 minutes](../../constraints/con/exam_timetable.md) for the supervised exam.
        Reserve lab 11 for defenses, subject to timetable confirmation.
        Check [defense capacity](../../assessment/exam.md#defense-capacity) with no early volunteers and account for outstanding [practical checks](../../assessment/assessment.md#missed-practical-checks).

        The in-class exam frees the five independent hours previously [budgeted for a recording](../../curriculum/overview.md#delivery-constraints).
        It places the whole investigation and submission inside lab 10, so time both together before committing to the schedule.
      "%,
    },
    {
      heading = "S27 review",
      text = m%"
        Reserving setup time addresses [RISK:concurrent_downloads](../../risks/risk/concurrent_downloads.md) and [RISK:laptop_differences](../../risks/risk/laptop_differences.md) to protect practice for [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md).
        It leaves repeat starts untested.
        [Keeping the quiz reduces recovery time in lab 10](../../risks/risk/investigation_timeout.md).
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
