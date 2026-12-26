{
  id = "CMP:recover_service",
  key = "recover_service",
  title = "Recover one service without losing state",
  status = "proposed",
  expected_performance = "Given a transient failure on a disposable instance, the student can restore the affected service while preserving an unaffected dependency and its data.",
  observable_evidence = [
    "Record the symptom, service status, database uptime and a distinctive saved vote before intervention.",
    "Select the affected service from the evidence and explain the scope of the recovery operation.",
    "Replay the request, check database continuity and retrieve the same vote by identity and value.",
  ],
  lab_practice = "Restart a hung poll API while the database stays healthy.",
  exam = {
    coverage = "Not required",
    summary = "Restoring service while preserving data",
    individual_evidence = m%"
      On a second instance with a stalled web service and a responsive API, choose the service to restart.
      Verify the page, database uptime and a fresh vote saved before the fault.
    "%,
    minimum = m%"
      None proposed for this target.
      The exam can end with a verified patch and no operational recovery.
    "%,
  },
  dependencies = "Use [reachability probes](localize_reachability_failure.md) and [stored state](inspect_stored_state.md) to verify the result.",
  permitted_support = m%"
    The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
    Staff supply a disposable stack, service map, prepared probes, read-only lookup and restart instructions.
  "%,
  rationale = m%"
    A demo can come back online after a full reset while the customer’s original data has disappeared.
    See the [containers example](../../plans/plan/PLAN-03/README.md#instructor-guide).
  "%,
} | (import "../competency.ncl")
