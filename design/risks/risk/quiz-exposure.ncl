{
  id = "RISK:quiz-exposure",
  key = "quiz-exposure",
  title = "Later groups receive exposed quiz sets",
  status = "open",
  iteration = "S27",
  owner = "Quiz coordinator",
  likelihood = "medium",
  impact = "medium",
  event = "If the generator changes order alone, earlier groups may reveal entire papers and later marks may reflect recall of shared answers.",
  likelihood-reason = m%"
    [PP:limited-test-variants](../../pain-points/pp/limited-test-variants.md) reports eight earlier combinations.
    [ASM:group-schedule](../../assumptions/asm/group-schedule.md) and [ASM:undisclosed-help](../../assumptions/asm/undisclosed-help.md) leave actual overlap and sharing uncertain.
  "%,
  impact-reason = m%"
    Exposure compromises comparable quiz conditions under [CON:consistent-delivery](../../constraints/con/consistent-delivery.md).
    A reserve set can limit the affected sittings.
  "%,
  review-trigger = m%"
    Review when assigning variants and before each later sitting.
    Flag identical unordered item sets across time slots or a disclosed question.
  "%,
  prevention = "Compare item IDs across actual papers and reserve equivalent alternatives for later groups.",
  contingency = "Replace exposed sets and refer completed affected sittings for a common review.",
  verification = "Generate the full roster including make-ups, compare overlap ignoring order and have reviewers check equivalent coverage and difficulty.",
  remaining-exposure = "Distinct sets can still share decisive items.",
  next-review = m%"
    Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
    See [review responsibilities](../README.md#s27-review) and TASK-94.
  "%,
} | (import "../risk.ncl")
