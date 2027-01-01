{
  key = "combine-assessments",
  title = "Require both component minimums and an overall pass",
  status = "Provisional grading model",
  introduction = m%"
    Check each component separately and then check the overall score.
    Use the [working weights](../../assessment/assessment.md#working-grading-model) of 30% labs, 40% quizzes and 30% individual exam for planning.
  "%,
  sections = [
    {
      heading = "Why check the components separately?",
      text = m%"
        A weighted total alone lets strength in one area hide missing evidence in another.
        Strong [lab results](grade-lab-results.md) cannot make up for missing evidence of [conceptual reasoning](assess-concepts-on-paper.md) or [individual investigation](../../assessment/exam.md).
        Conversely, a student who meets each component minimum can still fall short of the proposed overall mark.
        A lab pass also depends on [checkpoint defense participation](require-checkpoint-defenses.md).
      "%,
    },
    {
      heading = "Status and review",
      text = m%"
        The [passing criteria](../../assessment/assessment.md#passing-criteria) mark the lab and quiz requirements as agreed, although the [handoff](../../handoff.md#grading-details) lists them as open.
        The exam minimums, weights for the new exam and overall pass mark remain provisional.
        Review [TA judgments in the exam pilot](../../assessment/grading.md#pilot-before-setting-policy) and confirm university grading and reassessment rules before publishing a final pass formula.
      "%,
    },
  ],
} | (import "../decision.ncl")
