{
  id = "RISK:inconsistent-prompting",
  key = "inconsistent-prompting",
  title = "Defense prompts and hints change the pass decision",
  status = "open",
  iteration = "S27",
  owner = "Exam coordinator",
  likelihood = "medium",
  impact = "high",
  event = "If a changed case is easier or the TA names the evidence, a rehearsed answer may count as independent or equivalent work may receive different judgments.",
  likelihood-reason = m%"
    [ASM:undisclosed-help](../../assumptions/asm/undisclosed-help.md) permits prior exposure as a planning assumption.
    No paired ratings yet establish prompt equivalence or agreement.
  "%,
  impact-reason = m%"
    One unsupported pass defeats [TOS:supported-passes](../../threshold-of-success/tos/supported-passes.md).
    Inconsistent judgments also distort [TOS:cohort-attainment](../../threshold-of-success/tos/cohort-attainment.md) and breach [CON:consistent-delivery](../../constraints/con/consistent-delivery.md).
  "%,
  review-trigger = m%"
    Review before the pilot and throughout regular and replacement defenses.
    Flag a minimum on which reviewers disagree, missing help notes or a supplied choice credited as independent.
  "%,
  prevention = "Calibrate comparable changed cases and record the prompt, prediction, evidence choice, result and exact help.",
  contingency = "Hold disputed judgments for moderation and obtain a fresh independent choice under approved reassessment rules if needed.",
  verification = "Have two TAs independently score borderline and pre-seen work, compare each minimum and repeat on new prompts within full slots.",
  remaining-exposure = "Agreement cannot establish authorship of the entire submission under [CON:supervision-limits](../../constraints/con/supervision-limits.md).",
  next-review = m%"
    Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
    See [review responsibilities](../README.md#s27-review) and TASK-97 and TASK-98.
  "%,
} | (import "../risk.ncl")
