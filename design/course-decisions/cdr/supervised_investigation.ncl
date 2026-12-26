{
  id = "CDR:supervised_investigation",
  key = "supervised_investigation",
  title = "Conduct the investigation during a supervised lab",
  status = "Current exam direction, timing unverified",
  introduction = m%"
    Current exam direction, 20 December 2026.
    Timing remains unverified.
  "%,
  sections = [
    {
      heading = "What should students submit, and when?",
      text = m%"
        The [earlier project](https://github.com/inno-s27-set/course/blob/a4737b215210eae62c58049b11966ddf07735115/design/assessment/final.md) asked students to record a demonstration at home and defend it in person.
        To isolate the choice of format, this comparison assumes the same [staff-prepared incident](staff_prepared_incident.md) and [live defense](live_defense.md) for all three options.
        These are expected tradeoffs pending the exam pilot.

        | Format                    | Student time and evidence                                                                                                                                   | TA workload                                                                                        |
        | ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------- |
        | Take-home recording       | Students can revisit the investigation and show the tools in action. Selecting and rehearsing a sequence takes time and can obscure how they chose a check. | TAs review demonstrations in advance and locate decisive observations during playback.             |
        | Take-home written report  | Students can pursue alternative explanations and refine the report without producing a video. Time spent on the task can vary widely.                       | TAs can inspect exact values and commands but may need a live demonstration to resolve gaps.       |
        | Supervised written report | Everyone has the same time budget. Setup failures and slow writing leave less time to investigate.                                                          | TAs review the same written evidence and must also handle disruptions while supervising the group. |
      "%,
    },
    {
      heading = "Decision and consequences",
      text = m%"
        Have students submit a short report and the applied repair before leaving [lab 10](../../assessment/exam.md#lab-10).
        The TA needs the observations that distinguish two causes and the results that distinguish two repairs.
        A report can preserve those values, and students already demonstrate the decisive check live.
        That makes the additional production and review time of a recording hard to justify.

        The common time budget tips the choice toward supervised work over a take-home report.
        It limits how much extra time students can spend refining the submission, at the cost of less room for reflection and recovery.
        [Supervision on personal laptops](../../constraints/con/supervision_limits.md) cannot establish who produced every part of the report.
        The changed case in the defense remains essential evidence of individual reasoning.
      "%,
    },
    {
      heading = "S27 review",
      text = m%"
        A common supervised window limits unequal preparation time for [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md).
        Keeping a written account alongside the repair helps reviewers locate evidence for [TOS:supported_passes](../../threshold-of-success/tos/supported_passes.md) and may reduce review time in [RISK:marking_delay](../../risks/risk/marking_delay.md).
        [The deadline leaves less time to recover](../../risks/risk/investigation_timeout.md).
      "%,
    },
    {
      heading = "Revisit when",
      text = m%"
        During the [exam pilot](../../assessment/exam.md#defense-capacity), track time spent on setup, investigation, writing and submission within the [165-minute window](../../constraints/con/exam_timetable.md).
        If students can explain a decisive check but repeatedly run out of time to document it, try a shorter report and compare it with take-home work.
        If machine failures determine who finishes, test recovery arrangements before retaining the time limit.

        Have two TAs independently identify the decisive evidence in the same reports.
        If they disagree because an observation is missing, test whether a short demonstration resolves the disagreement within the defense slot.
        If early defenses leave students waiting for help with technical failures, try separate supervision or move all defenses to dedicated slots.
      "%,
    },
  ],
} | (import "../decision.ncl")
