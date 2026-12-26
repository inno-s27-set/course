{
  id = "CMP:communicate_evidence",
  key = "communicate_evidence",
  title = "Communicate evidence for a decision",
  status = "proposed",
  expected_performance = "The student can select and explain enough evidence for a teammate to repeat a check and judge the scope of the conclusion.",
  observable_evidence = [
    "Identify the revision, fixture, input and steps needed for replay.",
    "Connect a requirement and prediction to the actual observation and recommendation.",
    "State what remains uncertain and what further observation would resolve it.",
  ],
  lab_practice = "Exchange a vote-switch report with a partner and find any missing replay steps.",
  exam = {
    coverage = "Partial",
    summary = "Explanation required, teammate replay untested",
    individual_evidence = m%"
      Independently hand over a changed case.
      Explain why correct counts without elapsed time leave the latency verdict open and specify what to measure.
    "%,
    minimum = m%"
      None proposed for this target.
      The exam requires explanations within investigation, evaluation and live reasoning.
      It does not ask a colleague to replay the handover.
    "%,
  },
  dependencies = "Use evidence from [reproduction](reproduce_discrepancy.md) or a [compliance check](judge_compliance.md).",
  permitted_support = m%"
    The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
    Staff supply a short report template, scenario and run results.
  "%,
  rationale = "A teammate deciding whether to release a change needs to distinguish what was measured from what was assumed.",
} | (import "../competency.ncl")
