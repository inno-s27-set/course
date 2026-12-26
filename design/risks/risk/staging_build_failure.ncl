{
  id = "RISK:staging_build_failure",
  key = "staging_build_failure",
  title = "A failed staging build cannot be recovered in class",
  status = "open",
  iteration = "S27",
  owner = "Lab infrastructure lead",
  likelihood = "medium",
  impact = "high",
  event = "Building from source over SSH may exhaust VM resources or lose network access mid-update, leaving students investigating the wrong revision.",
  likelihood_reason = m%"
    [CON:staging_vm_resources](../../constraints/con/staging_vm_resources.md) limits each VM to two CPUs and 4 GB.
    [CON:deployment_access](../../constraints/con/deployment_access.md) explains the route choice but gives no student build timings.
  "%,
  impact_reason = "A mismatched deployment invalidates the comparison needed for [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md) and rebuilding consumes [CON:investigation_time](../../constraints/con/investigation_time.md) time.",
  review_trigger = m%"
    Review before each staging lab and after a retry.
    Flag a revision mismatch, failed checker or recovery that cuts into investigation.
  "%,
  prevention = "Record the revision and baseline state and rehearse an idempotent reset with the checker running.",
  contingency = m%"
    Restore a known working snapshot and verify the revision before resuming.
    Defer the comparison if access remains down.
  "%,
  verification = "Interrupt a deployment on the target VM, retry twice and compare revision, data and checker output with a clean start within the lab budget.",
  remaining_exposure = "A campus outage may also block the recovery path.",
  next_review = m%"
    Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
    See [review responsibilities](../README.md#s27-review) and TASK-90.
  "%,
} | (import "../risk.ncl")
