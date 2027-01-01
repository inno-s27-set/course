{
  key = "supply-lab-checks",
  title = "Have students adapt working checks supplied by staff",
  status = "Current lab design",
  introduction = m%"
    Staff supply testable scenarios, acceptance thresholds, instrumentation, configuration, working tests and short syntax references.
    Students [adapt the checks](../../delivery/independent-work.md#what-students-change), choose evidence and explain the result.
  "%,
  sections = [
    {
      heading = "Why start with a working check?",
      text = m%"
        [Required work must be feasible without AI](../../constraints/con/feasibility-without-ai.md).
        The course provides no free coding agent and [rules out AI assistance in labs and exams](../../constraints/con/ai-assistance.md).
        Starting from a working check lets beginners test a prediction against the [documented requirements](maintain-course-documentation.md) even if they cannot yet write a script from scratch.
        They get less practice writing scripts and eliciting requirements, neither of which SET requires.
      "%,
    },
    {
      heading = "What to verify before release",
      text = m%"
        For [consistent delivery](../../constraints/con/consistent-delivery.md), document expected behavior, starting states, resets, permitted help, observable evidence and grading examples.
        Ask another instructor to identify the decision left to the student and the evidence that would support it.
        If running the example unchanged answers the question, revise the task and [review the prompts](design-investigations.md).
        If beginners cannot run or adapt it in a [timed exercise](../../delivery/independent-work.md#timed-exercise), revise the starting materials to address [dependence on AI](../../risks/risk/ai-dependency.md).
      "%,
    },
  ],
} | (import "../decision.ncl")
