{
  id = "CMP:recover_service",
  key = "recover_service",
  title = "Recover one service without losing state",
  status = "proposed",
  expected_performance = "Given a transient failure on a disposable instance, the student can restore the affected service while preserving an unaffected dependency and its data.",
  rationale = m%"
    A demo can come back online after a full reset while the customer’s original data has disappeared.
    See the [containers example](../../plans/plan/PLAN-03/README.md#instructor-guide).
  "%,
  observable_evidence = [
    "Record the symptom, service status, database uptime and a distinctive saved vote before intervention.",
    "Select the affected service from the evidence and explain the scope of the recovery operation.",
    "Replay the request, check database continuity and retrieve the same vote by identity and value.",
  ],
} | (import "../competency.ncl")
