{
  key = "schedule-opening-quizzes",
  title = "Keep the opening quiz in lab 10",
  status = "Provisional schedule",
  introduction = m%"
    Start labs 2–10 with a 15-minute [paper quiz](assess-concepts-on-paper.md).
    The last quiz shares a session with the [supervised investigation](supervised-investigation.md).
  "%,
  sections = [
    {
      heading = "Why keep the ninth quiz?",
      text = m%"
        Keeping the [planned sequence](../../../students/quizzes.md#what-to-revise) gives students a quiz on week 9 and preserves the [best-eight calculation](../../assessment/assessment.md#quiz-weights).
        Giving the exam all 180 minutes instead would leave more time to recover from a slow start or a failed submission.
        Keeping the quiz leaves [165 minutes for the exam](../../constraints/con/exam-timetable.md).
      "%,
    },
    {
      heading = "Revisit when",
      text = m%"
        In the [exam pilot](../../assessment/exam.md#lab-10), compare matched cases with and without the quiz.
        Compare the time left for recovery after a disruption in each case.
        If students [finish only with the full session](../../risks/risk/investigation-timeout.md), reconsider where to put the ninth quiz.
      "%,
    },
  ],
} | (import "../decision.ncl")
