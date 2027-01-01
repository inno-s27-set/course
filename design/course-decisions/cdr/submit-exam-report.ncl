{
  key = "submit-exam-report",
  title = "Collect a short written report with the applied repair",
  status = "Current exam direction",
  introduction = m%"
    Current exam direction, 20 December 2026.
    The [proposed submission](../../assessment/exam.md#proposed-report-in-the-assigned-repository) pairs the report and applied repair at the same revision.
  "%,
  sections = [
    {
      heading = "Why replace the recording?",
      text = m%"
        The [earlier project](https://github.com/inno-s27-set/course/blob/a4737b215210eae62c58049b11966ddf07735115/design/assessment/final.md) asked students to record a demonstration at home and defend it in person.
        A recording shows tools in action, but rehearsing a sequence can hide how the student chose a check.
        Dropping the recording frees the [five independent hours budgeted for production](../../curriculum/overview.md#delivery-constraints) and saves TAs from searching for decisive observations during playback.

        A report can preserve the exact observations that distinguish two causes and the results that distinguish [two repairs](evaluate-supplied-repairs.md).
        Students already demonstrate a check in the [live defense](live-defense.md).
        A concise report may reduce [marking time](../../risks/risk/marking-delay.md), but a missing observation can leave a [pass unsupported](../../threshold-of-success/tos/supported-passes.md).
      "%,
    },
    {
      heading = "Revisit when",
      text = m%"
        Have two TAs independently identify the decisive evidence in the same reports.
        If they disagree because an observation is missing, test whether a short demonstration resolves the disagreement within the [defense slot](../../assessment/exam.md#defense-capacity).
      "%,
    },
  ],
} | (import "../decision.ncl")
