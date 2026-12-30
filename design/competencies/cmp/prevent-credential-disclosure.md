<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/prevent-credential-disclosure.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:prevent-credential-disclosure · Prevent credential disclosure

## Description

The student can decide whether diagnostic evidence is safe to share and identify the response to an exposure that has already occurred.

## Why it matters

A perfectly reproducible bug report can give readers access to the reporter’s session.
Editing the report cannot invalidate copies already seen.
See the [security example](../../delivery/trace-vote.md#deployment-and-secrets).

## Proficiency by indicator

See [proposed SET expectations](../../curriculum/expectations.md) for the meaning of entry, minimum and target.
These proposals do not change grading rules.

### Identify sensitive fields and their audiences (`map-exposure`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use the supplied field guide to explain which sample values are sensitive and who can see them.
  **Evidence.**
  Field names and the audience for each copy, with values withheld.
  **Tools.** None
- **Intermediate.**
  For a changed diagnostic bundle, locate sensitive fields and justify the audience for each destination.
  **Evidence.**
  An inventory linking sensitive fields to copies and recipients.
  **Tools.** None
- **Advanced.**
  When logs are forwarded automatically, trace indirect copies and explain where access is uncertain.
  **Evidence.**
  A copy history, known audiences and unverified destinations.
  **Tools.** None

### Prepare a safe diagnostic excerpt (`redact-excerpt`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Apply a supplied masking example and explain why the remaining fields help investigation.
  **Evidence.**
  A sanitized excerpt retaining the operation and failure detail.
  **Tools.** None
- **Intermediate.**
  For another incident, choose what to remove and justify what a teammate can still investigate.
  **Evidence.**
  An excerpt free of credentials with useful context and a reason for each retained field.
  **Tools.** None
- **Advanced.**
  When repeated values link several logs, replace them consistently and explain what the sanitized evidence can no longer show.
  **Evidence.**
  Safe correlated excerpts and a stated loss of diagnostic detail.
  **Tools.** None

### Choose a response to possible disclosure (`respond-to-disclosure`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use the reporting guide to explain the difference between a private draft and an already shared copy.
  **Evidence.**
  Two response choices with the notification and replacement trigger.
  **Tools.** None
- **Intermediate.**
  For a changed sharing history, determine who had access and justify when to notify the owner and request revocation or replacement.
  **Evidence.**
  A timeline and a response under the supplied procedure, without copying the credential.
  **Tools.** None
- **Advanced.**
  When audience history is incomplete, apply the procedure to possible exposure and explain which facts still need confirmation.
  **Evidence.**
  A precautionary response, owner notification decision and unresolved access questions.
  **Tools.** None
