{
  key = "prevent-credential-disclosure",
  title = "Prevent credential disclosure",
  status = "proposed",
  description = "The student can decide whether diagnostic evidence is safe to share and identify the response to an exposure that has already occurred.",
  rationale = m%"
    A perfectly reproducible bug report can give readers access to the reporter’s session.
    Editing the report cannot invalidate copies already seen.
    See the [security example](../../delivery/trace-vote.md#deployment-and-secrets).
  "%,
  indicators-order = ["map-exposure", "redact-excerpt", "respond-to-disclosure"],
  indicators = {
    map-exposure = {
      action = "Identify sensitive fields and their audiences",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Use the supplied field guide to explain which sample values are sensitive and who can see them.",
          evidence = "Field names and the audience for each copy, with values withheld.",
        },
        intermediate = {
          tools = [],
          performance = "For a changed diagnostic bundle, locate sensitive fields and justify the audience for each destination.",
          evidence = "An inventory linking sensitive fields to copies and recipients.",
        },
        advanced = {
          tools = [],
          performance = "When logs are forwarded automatically, trace indirect copies and explain where access is uncertain.",
          evidence = "A copy history, known audiences and unverified destinations.",
        },
      },
    },
    redact-excerpt = {
      action = "Prepare a safe diagnostic excerpt",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Apply a supplied masking example and explain why the remaining fields help investigation.",
          evidence = "A sanitized excerpt retaining the operation and failure detail.",
        },
        intermediate = {
          tools = [],
          performance = "For another incident, choose what to remove and justify what a teammate can still investigate.",
          evidence = "An excerpt free of credentials with useful context and a reason for each retained field.",
        },
        advanced = {
          tools = [],
          performance = "When repeated values link several logs, replace them consistently and explain what the sanitized evidence can no longer show.",
          evidence = "Safe correlated excerpts and a stated loss of diagnostic detail.",
        },
      },
    },
    respond-to-disclosure = {
      action = "Choose a response to possible disclosure",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Use the reporting guide to explain the difference between a private draft and an already shared copy.",
          evidence = "Two response choices with the notification and replacement trigger.",
        },
        intermediate = {
          tools = [],
          performance = "For a changed sharing history, determine who had access and justify when to notify the owner and request revocation or replacement.",
          evidence = "A timeline and a response under the supplied procedure, without copying the credential.",
        },
        advanced = {
          tools = [],
          performance = "When audience history is incomplete, apply the procedure to possible exposure and explain which facts still need confirmation.",
          evidence = "A precautionary response, owner notification decision and unresolved access questions.",
        },
      },
    },
  },
} | (import "../competency.ncl")
