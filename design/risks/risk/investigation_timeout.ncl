{
  id = "RISK:investigation_timeout",
  key = "investigation_timeout",
  title = "Lab 10 ends before students can submit",
  status = "open",
  iteration = "S27",
  owner = "Exam coordinator",
  likelihood = "high",
  impact = "high",
  event = "The retained quiz and supervised deadline may leave too little time for setup, investigation, writing and receipt, especially during interruptions.",
  likelihood_reason = m%"
    [CON:exam_timetable](../../constraints/con/exam_timetable.md) leaves 165 minutes and the [timing plan](../../assessment/exam.md#lab-10) uses the entire window.
    Beginner speed under [ASM:prior_tool_experience](../../assumptions/asm/prior_tool_experience.md) is unknown.
  "%,
  impact_reason = m%"
    An unfinished attempt can prevent a valid demonstration for [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md).
    Early defenses can divert the only supervisor under [CON:group_staffing](../../constraints/con/group_staffing.md).
  "%,
  review_trigger = m%"
    Review during the pilot and each sitting.
    Flag any missing receipt 165 minutes after quiz collection, delayed technical help or omitted comparison.
  "%,
  prevention = "Rehearse a short report and protected submission time with no early defenses as the baseline.",
  contingency = m%"
    Stop early defenses, log interruptions and seek authorized replacement sittings.
    Revisit quiz placement if only 180 minutes works.
  "%,
  verification = "Compare matched fresh cases with and without the quiz and record times by phase, incomplete work, help waits and recovery after a machine failure.",
  remaining_exposure = "A shorter report may omit evidence needed for grading.",
  next_review = m%"
    Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
    See [review responsibilities](../README.md#s27-review) and TASK-95.
  "%,
} | (import "../risk.ncl")
