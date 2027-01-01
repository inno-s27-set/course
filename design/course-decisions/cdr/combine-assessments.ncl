{
  key = "combine-assessments",
  title = "Require both component minimums and an overall pass",
  status = "Provisional grading model",
  introduction = "Use the [working weights](../../assessment/assessment.md#working-grading-model) of 30% labs, 40% quizzes and 30% individual exam for planning.",
  sections = [
    {
      heading = "Why check the components separately?",
      text = m%"
        A weighted total alone lets strength in one area hide missing evidence in another.
        [Lab results](grade-lab-results.md) show what worked, closed-book quizzes sample conceptual reasoning and the [exam](../../assessment/exam.md) tests individual investigation and evaluation.
        Check each component separately and then check the overall score.
        A student with a high total can still need reassessment.

        For [practical checks](../../assessment/assessment.md#exercise-checkpoints), the TA chooses a published question at a completed exercise checkpoint and asks the student to demonstrate the step.
        Both [scheduled checks](../../assessment/assessment.md#frequency) are required for a lab pass, and a guided demonstration counts.
        The answer earns no points.
        Keep these demonstrations separate from [peer approval](review-in-pairs.md).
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
