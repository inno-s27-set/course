{
  id = "CMP:prevent_credential_disclosure",
  key = "prevent_credential_disclosure",
  title = "Prevent credential disclosure",
  status = "proposed",
  expected_performance = "The student can decide whether diagnostic evidence is safe to share and identify the response to an exposure that has already occurred.",
  rationale = m%"
    A perfectly reproducible bug report can give readers access to the reporter’s session.
    Editing the report cannot invalidate copies already seen.
    See the [security example](../../plans/security.md#deployment-and-secrets).
  "%,
  observable_evidence = [
    "Identify sensitive fields and who could see each copy.",
    "Prepare a safe excerpt that retains the information needed to investigate.",
    "Distinguish a private draft from a disclosed credential and explain when to notify the owner and request revocation or replacement.",
  ],
} | (import "../competency.ncl")
