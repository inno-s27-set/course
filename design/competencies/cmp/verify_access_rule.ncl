{
  id = "CMP:verify_access_rule",
  key = "verify_access_rule",
  title = "Verify an access rule",
  status = "proposed",
  expected_performance = "Given an access rule, the student can establish whether the permitted actor can perform an action and the restricted actor is prevented from changing state.",
  observable_evidence = [
    "Choose an authorized control and a restricted session for the same resource.",
    "Compare responses and resulting state from equivalent starting conditions.",
    "Explain whether the evidence distinguishes enforcement from a broken action or a misleading response.",
  ],
  lab_practice = "Try closing an open poll as another teacher and as its owner.",
  exam = {
    coverage = "Not required",
    summary = "Checking denial and legitimate access",
    individual_evidence = m%"
      For a different poll, identify the owner and show whether voting remains open after denial and closes after the owner acts.
      Explain why a denial message alone is insufficient.
    "%,
    minimum = m%"
      None proposed for this target.
      The exam may sample a different quality criterion.
      Checking vote counts tells us nothing about who is allowed to vote.
    "%,
  },
  dependencies = "[Judging compliance](judge_compliance.md) supplies the basis for the verdict.",
  permitted_support = m%"
    The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
    Staff supply an ownership rule, two teacher sessions, a working close request and reset instructions.
  "%,
  rationale = "A release reviewer needs to check both that unauthorized changes are blocked and that legitimate users can still work.",
} | (import "../competency.ncl")
