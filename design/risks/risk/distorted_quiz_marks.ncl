{
  id = "RISK:distorted_quiz_marks",
  key = "distorted_quiz_marks",
  title = "Quiz wording or coverage distorts marks",
  status = "open",
  iteration = "S27",
  owner = "Quiz coordinator",
  likelihood = "high",
  impact = "medium",
  event = "An ambiguous stem or an untaught prerequisite may cause prepared students to lose marks for reasons unrelated to the intended outcome.",
  likelihood_reason = m%"
    [PP:imprecise_questions](../../pain-points/pp/imprecise_questions.md) and [PP:uncovered_questions](../../pain-points/pp/uncovered_questions.md) report both defects and nine quizzes create repeated opportunities.
    Item frequency is unknown.
  "%,
  impact_reason = m%"
    [CON:consistent_delivery](../../constraints/con/consistent_delivery.md) requires comparable delivery.
    A disputed item affects marks, though staff can review and rescore it.
  "%,
  review_trigger = m%"
    Review before printing and after each sitting.
    Flag competing defensible answers or an answer with no support in the material available before the quiz.
  "%,
  prevention = "Have two reviewers answer independently and cite the taught basis for each option.",
  contingency = "Replace the item before use or refer affected papers for a consistent scoring correction under approved rules.",
  verification = "Repeat the blind review and compare corrected marks across every affected variant against the agreed key.",
  remaining_exposure = "Agreement between authors can still hide beginner misinterpretations.",
  next_review = m%"
    Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
    See [review responsibilities](../README.md#s27-review) and TASK-94.
  "%,
} | (import "../risk.ncl")
