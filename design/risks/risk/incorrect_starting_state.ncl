{
  id = "RISK:incorrect_starting_state",
  key = "incorrect_starting_state",
  title = "Published variants contain the wrong starting state",
  status = "open",
  iteration = "S27",
  owner = "Release owner unassigned",
  likelihood = "medium",
  impact = "high",
  event = "Independent branches can miss a shared fix or export private history, so students may receive a broken fixture or a revealed solution.",
  likelihood_reason = m%"
    The [release trial](../../labs/lifecycle.md#prepare-and-publish-a-lab) requires selective updates and fresh exports.
    Reproduction has yet to be demonstrated.
  "%,
  impact_reason = "An entire group could lose comparable practice under [CON:consistent_delivery](../../constraints/con/consistent_delivery.md) or see the answer before demonstrating [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md).",
  review_trigger = m%"
    Review before publication and after each shared correction.
    Stop on a missing intended fault, unexpected history or exposed answer.
  "%,
  prevention = "Record base and branch revisions, required history and expected failing and passing cases per release.",
  contingency = "Withdraw the export, rebuild from verified revisions and replace any exposed assessment case.",
  verification = "Apply one fix to two branches, independently reproduce both exports and inspect student-visible history and behavior from clean forks.",
  remaining_exposure = "Withdrawal cannot erase copies already shared under [ASM:undisclosed_help](../../assumptions/asm/undisclosed_help.md).",
  next_review = m%"
    Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
    See [review responsibilities](../README.md#s27-review) and TASK-91.
  "%,
} | (import "../risk.ncl")
