{
  key = "require-checkpoint-defenses",
  title = "Require two practical demonstrations without scoring answers",
  status = "Current lab pass requirement",
  introduction = m%"
    Require participation in both [scheduled checkpoint defenses](../../assessment/assessment.md#frequency) for a lab pass.
    At a completed [exercise checkpoint](../../assessment/assessment.md#exercise-checkpoints), the TA chooses a published question and asks the student to demonstrate the step.
  "%,
  sections = [
    {
      heading = "Why count participation?",
      text = m%"
        A [formative check](../../assessment/assessment.md#formative-checkpoint-defenses) gives the TA a chance to correct a misunderstanding while the work is still available.
        Each student demonstrates the step to the TA even if a [peer has approved the change](review-in-pairs.md).

        Scoring the answer could discourage students from seeking help.
        A guided demonstration counts and the answer earns no points.
        The [live defense](live-defense.md) tests independent reasoning separately.
      "%,
    },
    {
      heading = "Revisit when",
      text = m%"
        Time demonstrations and [requests for help](../../assessment/assessment.md#balancing-help-and-checkpoint-defenses) with a full group.
        If visits routinely spill into later labs, review the schedule and [make-up capacity](../../assessment/assessment.md#missed-checkpoint-defenses) before changing the frequency.
      "%,
    },
  ],
} | (import "../decision.ncl")
