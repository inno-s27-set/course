{
  id = "RISK:evidence_policy_conflict",
  key = "evidence_policy_conflict",
  title = "Evidence handling conflicts with university rules",
  status = "open",
  iteration = "S27",
  owner = "Policy liaison unassigned",
  likelihood = "medium",
  impact = "high",
  event = "If staff assume permission to store, share or reuse assessment evidence, a retention or appeals rule may prohibit the planned audit or expose private records.",
  likelihood_reason = m%"
    The [grading baseline](../../assessment/assessment.md#grading-baseline-for-the-individual-exam) explicitly leaves policy unresolved.
    [Public lab reports](../../assessment/assessment.md#required-lab-reports) can also expose private details in screenshots or logs.
    No violation is documented.
  "%,
  impact_reason = "Unauthorized access harms students and premature deletion can preclude appeals and verification of [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md) and [TOS:supported_passes](../../threshold-of-success/tos/supported_passes.md).",
  review_trigger = m%"
    Review before collecting data, before publishing reports, before each reassessment and at shutdown.
    Flag missing authority, an unexpected reader or a retention date before required review.
  "%,
  prevention = m%"
    Inspect reports and attachments for identifiers and credentials before pushing to a public fork.
    Confirm grading, appeal, recording, access and deletion rules with the university and assign authorized custodians for each source.
  "%,
  contingency = m%"
    Suspend affected collection or sharing, restrict access and refer conflicts to the university.
    If a credential was published, arrange immediate revocation even if the file has been removed.
    Use approved alternatives and declare evidence gaps.
  "%,
  verification = m%"
    In a private rehearsal, seed a mock report with dummy credentials and verify that reviewers remove them before release.
    Rehearse authorized retrieval, denied access, reassessment and scheduled deletion on synthetic records against written decisions.
  "%,
  remaining_exposure = "Rules or authorized personnel may change before the cutoff.",
  next_review = m%"
    Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
    See [review responsibilities](../README.md#s27-review) and TASK-99.
  "%,
} | (import "../risk.ncl")
