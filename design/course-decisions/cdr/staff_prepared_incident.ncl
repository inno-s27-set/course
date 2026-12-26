{
  id = "CDR:staff_prepared_incident",
  key = "staff_prepared_incident",
  title = "Use a staff-prepared incident even when the cause is known",
  status = "Revised exam direction",
  introduction = "Current exam direction, revised 22 December 2026.",
  sections = [
    {
      heading = "Why staff prepare the incident",
      text = m%"
        In the [earlier project](https://github.com/inno-s27-set/course/blob/a4737b215210eae62c58049b11966ddf07735115/design/assessment/final.md), students designed their own defect.
        That exercises causal reasoning, but the author already knows where to look.
        On 20 December we chose an unseen staff-prepared incident to reduce rehearsal while keeping the application familiar.
        That precaution could never establish unaided discovery.
        Students can read [all changes](release_changes_together.md) and may know the cause before running the system.
      "%,
    },
    {
      heading = "Decision and consequences",
      text = m%"
        Keep a small documented change to a [familiar application](evaluate_lecture_polls.md) for [lab 10](../../assessment/exam.md#lab-10).
        Staff can control the scope, trial the investigation within the [exam window](../../constraints/con/exam_timetable.md) and check that two causes fit the symptom alone.
        The incident can be familiar.
        Ask students to [explain the mechanism](../../competencies/cmp/diagnose_discrepancy.md), distinguish the predictions with matched evidence and account for a working comparison.
        In the [live defense](live_defense.md), change a condition and observe which check the student chooses and how they interpret it.
      "%,
    },
    {
      heading = "Revisit when",
      text = m%"
        During the exam pilot, try a rehearsed explanation against the criteria for [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md).
        If replay earns credit without a reasoned prediction or check, revise the prompt and marking examples to address [RISK:revealing_repairs](../../risks/risk/revealing_repairs.md).
        If learning the application crowds out investigation, simplify the change.
      "%,
    },
  ],
} | (import "../decision.ncl")
