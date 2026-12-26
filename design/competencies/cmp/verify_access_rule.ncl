{
  id = "CMP:verify_access_rule",
  key = "verify_access_rule",
  title = "Verify an access rule",
  status = "proposed",
  expected_performance = "Given an access rule, the student can establish whether the permitted actor can perform an action and the restricted actor is prevented from changing state.",
  rationale = "A release reviewer needs to check both that unauthorized changes are blocked and that legitimate users can still work.",
  observable_evidence = [
    "Choose an authorized control and a restricted session for the same resource.",
    "Compare responses and resulting state from equivalent starting conditions.",
    "Explain whether the evidence distinguishes enforcement from a broken action or a misleading response.",
  ],
} | (import "../competency.ncl")
