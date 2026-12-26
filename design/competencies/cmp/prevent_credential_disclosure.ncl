{
  id = "CMP:prevent_credential_disclosure",
  key = "prevent_credential_disclosure",
  title = "Prevent credential disclosure",
  status = "proposed",
  expected_performance = "The student can decide whether diagnostic evidence is safe to share and identify the response to an exposure that has already occurred.",
  observable_evidence = [
    "Identify sensitive fields and who could see each copy.",
    "Prepare a safe excerpt that retains the information needed to investigate.",
    "Distinguish a private draft from a disclosed credential and explain when to notify the owner and request revocation or replacement.",
  ],
  lab_practice = "Remove a dummy password from a local configuration excerpt while retaining the setting name and error.",
  exam = {
    coverage = "Not required",
    summary = "Recognizing exposure before sharing",
    individual_evidence = m%"
      Review a mock screenshot already posted to a shared issue.
      Identify the exposed session cookie, request invalidation and produce a safe replacement that retains the request ID.
    "%,
    minimum = m%"
      None proposed for this target.
      The exam can use evidence containing no sensitive fields.
    "%,
  },
  dependencies = m%"
    None within SET.
    Apply this check before [handing over evidence](communicate_evidence.md).
  "%,
  permitted_support = m%"
    The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
    Staff supply synthetic credentials, an audience description and a reporting procedure.
  "%,
  rationale = m%"
    A perfectly reproducible bug report can give readers access to the reporter’s session.
    Editing the report cannot invalidate copies already seen.
    See the [security example](../../plans/security.md#deployment-and-secrets).
  "%,
} | (import "../competency.ncl")
