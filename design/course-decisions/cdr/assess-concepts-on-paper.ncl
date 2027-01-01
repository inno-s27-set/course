{
  key = "assess-concepts-on-paper",
  title = "Test conceptual reasoning with closed-book paper quizzes",
  status = "Current quiz format",
  introduction = m%"
    Give students a changed case and print the commands, diagrams and observations needed to answer it.
    Use [closed-book paper quizzes](../../assessment/assessment.md#quiz-weights) without electronic devices.
  "%,
  sections = [
    {
      heading = "What the answers show",
      text = m%"
        Asking for a command from memory would be quicker to read but could reward recall without understanding.
        Supplying the command lets students reason about what a different input or constraint would change.
        A correct answer still gives no direct evidence of tool use.
        [Checkpoint defenses](require-checkpoint-defenses.md) give students a chance to demonstrate the operation.
      "%,
    },
    {
      heading = "Revisit when",
      text = m%"
        Time a practice paper with prepared students before fixing the reading load.
        If reading the supplied evidence consumes most of the [quiz slot](schedule-opening-quizzes.md), shorten the case and retest it.
        Check that [variants](../../assessment/assessment.md#equivalent-quiz-variants) still require the same reasoning.
      "%,
    },
  ],
} | (import "../decision.ncl")
