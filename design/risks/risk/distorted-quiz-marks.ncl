{
  id = "RISK:distorted-quiz-marks",
  key = "distorted-quiz-marks",
  title = "Quiz wording or coverage distorts marks",
  status = "open",
  iteration = "S27",
  owner = "Quiz coordinator",
  likelihood = "high",
  impact = "medium",
  event = "An ambiguous stem or an untaught prerequisite may cause prepared students to lose marks for reasons unrelated to the intended outcome.",
  likelihood-reason = m%"
    [PP:imprecise-questions](../../pain-points/pp/imprecise-questions.md) and [PP:uncovered-questions](../../pain-points/pp/uncovered-questions.md) report both defects and nine quizzes create repeated opportunities.
    Item frequency is unknown.
  "%,
  impact-reason = m%"
    [CON:consistent-delivery](../../constraints/con/consistent-delivery.md) requires comparable delivery.
    A disputed item affects marks, though staff can review and rescore it.
  "%,
  review-trigger = m%"
    Review before printing and after each sitting.
    Flag competing defensible answers or an answer with no support in the material available before the quiz.
  "%,
  prevention = "Have two reviewers answer independently and cite the taught basis for each option.",
  contingency = "Replace the item before use or refer affected papers for a consistent scoring correction under approved rules.",
  verification = "Repeat the blind review and compare corrected marks across every affected variant against the agreed key.",
  remaining-exposure = "Agreement between authors can still hide beginner misinterpretations.",
  next-review = m%"
    Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
    See [review responsibilities](../README.md#s27-review) and TASK-94.
  "%,
} | (import "../risk.ncl")
