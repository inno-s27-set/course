<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/prevent_credential_disclosure.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:prevent_credential_disclosure · Prevent credential disclosure

## Expected performance

The student can decide whether diagnostic evidence is safe to share and identify the response to an exposure that has already occurred.

## Observable evidence

- Identify sensitive fields and who could see each copy.
- Prepare a safe excerpt that retains the information needed to investigate.
- Distinguish a private draft from a disclosed credential and explain when to notify the owner and request revocation or replacement.

## Practice and individual evidence

- **Lab practice.**
  Remove a dummy password from a local configuration excerpt while retaining the setting name and error.
- **Possible individual demonstration.**
  Review a mock screenshot already posted to a shared issue.
  Identify the exposed session cookie, request invalidation and produce a safe replacement that retains the request ID.
- **Passing minimum.**
  None proposed for this target.
  The exam can use evidence containing no sensitive fields.

See the [shared limits on live assessment](../README.md#what-the-exam-can-establish).

## Dependencies

None within SET.
Apply this check before [handing over evidence](communicate_evidence.md).

## Permitted support

The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
Staff supply synthetic credentials, an audience description and a reporting procedure.

## Why it matters

A perfectly reproducible bug report can give readers access to the reporter’s session.
Editing the report cannot invalidate copies already seen.
See the [security example](../../plans/security.md#deployment-and-secrets).
