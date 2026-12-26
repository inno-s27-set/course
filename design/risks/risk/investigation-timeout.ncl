{
  id = "RISK:investigation-timeout",
  key = "investigation-timeout",
  title = "Lab 10 ends before students can submit",
  status = "open",
  iteration = "S27",
  owner = "Exam coordinator",
  likelihood = "high",
  impact = "high",
  event = "The retained quiz and supervised deadline may leave too little time for setup, investigation, writing and receipt, especially during interruptions.",
  likelihood-reason = m%"
    [CON:exam-timetable](../../constraints/con/exam-timetable.md) leaves 165 minutes and the [timing plan](../../assessment/exam.md#lab-10) uses the entire window.
    Beginner speed under [ASM:prior-tool-experience](../../assumptions/asm/prior-tool-experience.md) is unknown.
  "%,
  impact-reason = m%"
    An unfinished attempt can prevent a valid demonstration for [TOS:cohort-attainment](../../threshold-of-success/tos/cohort-attainment.md).
    Early defenses can divert the only supervisor under [CON:group-staffing](../../constraints/con/group-staffing.md).
  "%,
  review-trigger = m%"
    Review during the pilot and each sitting.
    Flag any missing receipt 165 minutes after quiz collection, delayed technical help or omitted comparison.
  "%,
  prevention = "Rehearse a short report and protected submission time with no early defenses as the baseline.",
  contingency = m%"
    Stop early defenses, log interruptions and seek authorized replacement sittings.
    Revisit quiz placement if only 180 minutes works.
  "%,
  verification = "Compare matched fresh cases with and without the quiz and record times by phase, incomplete work, help waits and recovery after a machine failure.",
  remaining-exposure = "A shorter report may omit evidence needed for grading.",
  next-review = m%"
    Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
    See [review responsibilities](../README.md#s27-review) and TASK-95.
  "%,
} | (import "../risk.ncl")
