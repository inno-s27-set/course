{
  id = "RISK:inconsistent_prompting",
  key = "inconsistent_prompting",
  title = "Defense prompts and hints change the pass decision",
  status = "open",
  iteration = "S27",
  owner = "Exam coordinator",
  likelihood = "medium",
  impact = "high",
  event = "If a changed case is easier or the TA names the evidence, a rehearsed answer may count as independent or equivalent work may receive different judgments.",
  likelihood_reason = m%"
    [ASM:undisclosed_help](../../assumptions/asm/undisclosed_help.md) permits prior exposure as a planning assumption.
    No paired ratings yet establish prompt equivalence or agreement.
  "%,
  impact_reason = m%"
    One unsupported pass defeats [TOS:supported_passes](../../threshold-of-success/tos/supported_passes.md).
    Inconsistent judgments also distort [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md) and breach [CON:consistent_delivery](../../constraints/con/consistent_delivery.md).
  "%,
  review_trigger = m%"
    Review before the pilot and throughout regular and replacement defenses.
    Flag a minimum on which reviewers disagree, missing help notes or a supplied choice credited as independent.
  "%,
  prevention = "Calibrate comparable changed cases and record the prompt, prediction, evidence choice, result and exact help.",
  contingency = "Hold disputed judgments for moderation and obtain a fresh independent choice under approved reassessment rules if needed.",
  verification = "Have two TAs independently score borderline and pre-seen work, compare each minimum and repeat on new prompts within full slots.",
  remaining_exposure = "Agreement cannot establish authorship of the entire submission under [CON:supervision_limits](../../constraints/con/supervision_limits.md).",
  next_review = m%"
    Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
    See [review responsibilities](../README.md#s27-review) and TASK-97 and TASK-98.
  "%,
} | (import "../risk.ncl")
