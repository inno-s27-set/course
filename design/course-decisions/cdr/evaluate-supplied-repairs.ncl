{
  key = "evaluate-supplied-repairs",
  title = "Prioritize diagnosis and evaluation of supplied repairs",
  status = "Current exam direction",
  introduction = m%"
    In the [individual exam](../../assessment/exam.md#lab-10), give students competing patches for the same fault.
    Assess how they investigate the fault independently and decide which repair the evidence supports.
  "%,
  sections = [
    {
      heading = "Why supply competing repairs?",
      text = m%"
        A reviewer needs to judge a change even when someone else wrote it.
        That responsibility is part of [every student’s preparation for Software Project](prepare-for-swp.md).
        Writing a repair from scratch would also exercise implementation, but slower implementers could spend the [exam window](../../constraints/con/exam-timetable.md) on a single attempt.
        Supplying patches protects time to test competing explanations but gives little evidence of a student's ability to implement a repair.
      "%,
    },
    {
      heading = "What the comparison must show",
      text = m%"
        Students [reproduce the discrepancy](../../competencies/cmp/reproduce-discrepancy.md), [trace the behavior](../../competencies/cmp/trace-behavior.md) and [explain the cause](../../competencies/cmp/diagnose-discrepancy.md).
        Several patches can pass the reported example.
        To [evaluate the repairs](../../competencies/cmp/evaluate-repairs.md), students need a case that distinguishes them.

        [Judging compliance](../../competencies/cmp/judge-compliance.md) also requires [evaluating the check](../../competencies/cmp/evaluate-check.md).
        Students must be able to explain when to improve a weak check, leave a correct implementation alone or reject every proposed repair.
        The [lab 10 brief](../../assessment/exam.md#lab-10) includes at least one repair that meets all mandatory criteria.
        The [release decision](release-changes-together.md) determines what students can inspect during diagnosis.
      "%,
    },
    {
      heading = "Revisit when",
      text = m%"
        In the [exam pilot](../../assessment/exam.md), try selecting the correct patch from the reported example alone.
        If that works, redesign the candidates to require a distinguishing case.
        If [visible repairs](../../risks/risk/revealing-repairs.md) still let students pass by matching code patterns without explaining behavior, reconsider how much of the repair to supply.
      "%,
    },
  ],
} | (import "../decision.ncl")
